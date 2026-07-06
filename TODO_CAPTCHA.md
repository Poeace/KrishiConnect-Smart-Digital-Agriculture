# CAPTCHA for Login Pages
Status: New feature - implementing.

**To Do:**
1. [x] app.py: Add random CAPTCHA gen/check for login/admin_login (import random/string, session)
2. [x] templates/login.html: Add CAPTCHA field above button
3. [x] templates/admin_login.html: Add CAPTCHA field above button
4. [x] Test: CAPTCHA validation on login attempts
5. [x] Update TODO

CAPTCHA feature complete: Random 5-char (alphanum) generated per GET, case-insensitive check in POST, regenerates on fail. Displayed as styled span + input field.
