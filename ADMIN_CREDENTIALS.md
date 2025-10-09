# Admin Credentials

## Default Admin Account

The OnlyPets application comes with a default admin account that is automatically created when the application starts for the first time.

### Admin Login Details

- **Email:** `admin@onlypets.com`
- **Password:** `admin123`

### How It Works

1. **Automatic Creation**: When you run the application for the first time, the system automatically creates the admin user in the MySQL database.

2. **Database Storage**: The admin credentials are stored in the `users` table in the MySQL database with admin privileges enabled.

3. **Configuration File**: The admin credentials are defined in `config/admin_config.py` for easy management and updates.

### Accessing Admin Features

1. Start the application by running `python main.py` or using `RUN_APP.bat`
2. Click the "Sign In" button in the top navigation
3. Enter the admin credentials:
   - Email: `admin@onlypets.com`
   - Password: `admin123`
4. You will be automatically redirected to the admin dashboard

### Admin Capabilities

- Manage pet adoption requests (approve/reject)
- View all bookings and manage them
- Access administrative controls
- Monitor application data

### Security Note

**Important**: Change the default admin password after first login for security purposes. You can do this by:
1. Logging in as admin
2. Going to your profile settings
3. Updating the password

### Troubleshooting

If you can't log in with the admin credentials:

1. **Check MySQL Connection**: Ensure XAMPP MySQL is running
2. **Database Initialization**: The admin user is created automatically when the app starts
3. **Fresh Installation**: If you pulled the project from GitHub, the admin user will be created on first run
4. **Check Console Output**: The application displays admin credentials in the console when it starts

### Technical Details

- Admin user ID: `admin001`
- Admin user is created in `data/mysql_data_manager.py`
- Configuration is managed in `config/admin_config.py`
- Credentials are displayed in console output when application starts
