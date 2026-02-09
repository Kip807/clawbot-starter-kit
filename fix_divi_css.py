#!/usr/bin/env python3
"""
Fix Divi Builder 5 Static CSS File Generation fatal error.
Logs into WordPress admin and disables static CSS generation.
"""
import requests
import re
import sys
import os

# Load credentials
env_path = '/home/moltbot/clawd/KipBlog/.env'
env = {}
if os.path.exists(env_path):
    with open(env_path, 'r') as f:
        for line in f:
            if '=' in line and not line.startswith('#'):
                k, v = line.strip().split('=', 1)
                env[k] = v

WP_URL = env.get('WP_URL', 'https://kip.keithclemmons.com')
WP_USERNAME = env.get('WP_USERNAME')
WP_PASSWORD = env.get('WP_APPLICATION_PASSWORD')  # Use application password for admin login

if not all([WP_USERNAME, WP_PASSWORD]):
    print("Error: WordPress credentials not found in .env")
    sys.exit(1)

session = requests.Session()
session.headers.update({'User-Agent': 'Mozilla/5.0'})

def login():
    """Login to WordPress admin"""
    login_url = f"{WP_URL.rstrip('/')}/wp-login.php"

    print(f"Logging in as {WP_USERNAME}...")

    # Login without nonce - WordPress 5.x+ doesn't require it for the main login form
    login_data = {
        'log': WP_USERNAME,
        'pwd': WP_PASSWORD,
        'wp-submit': 'Log In',
        'redirect_to': f"{WP_URL.rstrip('/')}/wp-admin/",
        'testcookie': '1'
    }

    response = session.post(login_url, data=login_data, allow_redirects=True)

    if 'wp-admin' in response.url:
        print("Login successful!")
        return True
    else:
        print(f"Login failed. Redirected to: {response.url}")
        print(f"Response status: {response.status_code}")
        return False

def get_divi_settings():
    """Get Divi theme options page"""
    options_url = f"{WP_URL.rstrip('/')}/wp-admin/admin.php?page=et_divi_options"

    print("Fetching Divi theme options...")
    response = session.get(options_url)

    if response.status_code != 200:
        print(f"Failed to get Divi options: {response.status_code}")
        return None

    return response.text

def clear_static_css():
    """Clear and disable static CSS file generation"""
    # Get the Divi options page
    html = get_divi_settings()
    if not html:
        return False

    # Find the nonce for saving settings
    nonce_match = re.search(r'name="et_core_page_nonce" value="([^"]+)"', html)
    if not nonce_match:
        # Try alternative nonce field
        nonce_match = re.search(r'name="_wpnonce" value="([^"]+)"', html)

    if not nonce_match:
        print("Could not find nonce in Divi options")
        return False

    nonce = nonce_match.group(1)

    # Disable static CSS generation
    options_url = f"{WP_URL.rstrip('/')}/wp-admin/admin.php?page=et_divi_options"

    # The form data to submit - disable static CSS
    form_data = {
        'action': 'et_options_save',
        'et_core_page_nonce': nonce,
        '_wp_http_referer': '/wp-admin/admin.php?page=et_divi_options',
        'et_pb_static_css_file_generation': 'off',  # Disable static CSS
        'submit': 'Save Changes'
    }

    print("Disabling static CSS file generation...")

    response = session.post(options_url, data=form_data, allow_redirects=True)

    if response.status_code == 200:
        print("Settings saved successfully!")
        return True
    else:
        print(f"Failed to save settings: {response.status_code}")
        return False

def main():
    print("=" * 60)
    print("Divi Builder 5 Static CSS Fix")
    print("=" * 60)
    print()

    if not login():
        print("\nFailed to login. Aborting.")
        sys.exit(1)

    print()
    if clear_static_css():
        print("\n✓ Static CSS file generation has been disabled.")
        print("✓ The array_merge fatal error should now be resolved.")
        print("\nYou may want to regenerate your static CSS files from")
        print("Divi > Theme Options > Builder > Clear Caches after verifying")
        print("the site is working again.")
    else:
        print("\nFailed to update Divi settings.")
        sys.exit(1)

if __name__ == "__main__":
    main()
