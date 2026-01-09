# User Configuration Manager

Python exercise: CRUD operations for user settings (theme, language, notifications) using dictionaries.

## Features
- `add_setting()` - Add new settings
- `update_setting()` - Update existing settings  
- `delete_setting()` - Delete settings
- `view_settings()` - Display formatted settings

All keys/values stored in lowercase. Keys capitalized on display.

## Demo

```python
test_settings = {'theme': 'dark'}

add_setting(test_settings, ('volume', 'high'))

→ "Setting 'volume' added with value 'high' successfully!"

update_setting(test_settings, ('theme', 'dark'))
→ "Setting 'theme' updated to 'dark' successfully!"

print(view_settings(test_settings))
```

Current User Settings:
Theme: dark
Volume: high

## Skills Demonstrated
- Dictionary manipulation (`in`, `del`, `.items()`)
- String formatting (`.lower()`, `.capitalize()`, f-strings)
- Error handling for missing keys