# 🏥 Healthcare Appointment Management System

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)](https://flask.palletsprojects.com)
[![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple.svg)](https://getbootstrap.com)
[![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange.svg)](https://mysql.com)

A comprehensive **Patient Appointment and Queue Management System** designed to streamline healthcare operations, minimize patient wait times, and enhance operational efficiency in healthcare settings.

## ✨ Features

### 👥 **Patient Features**
- 📅 **Easy Appointment Booking** - Intuitive booking form with time slot selection
- 👀 **Appointment Management** - View, track, and manage appointments
- 📱 **Responsive Design** - Mobile-friendly interface
- 🔔 **Real-time Queue Updates** - Track your position in the queue

### 👨‍💼 **Admin Features**
- 📊 **Dashboard Analytics** - Real-time statistics and insights
- 📋 **Queue Management** - Monitor and manage patient queues
- ✅ **Status Updates** - Mark appointments as completed/cancelled
- 🔄 **Auto-refresh** - Real-time queue updates every 30 seconds

### 🛠️ **System Features**
- 🔒 **Secure Database** - MySQL with proper relationships
- 🎨 **Modern UI** - Bootstrap 5 with custom medical theme
- ⚡ **Fast Performance** - Optimized queries and indexes
- 📈 **Scalable Architecture** - Clean, maintainable code

## 🚀 Quick Start

### Prerequisites
- **Python 3.7+**
- **MySQL Server 8.0+**
- **Git** (for cloning)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/healthcare-appointment-system.git
   cd healthcare-appointment-system
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Database Setup**
   ```bash
   # Open MySQL Workbench and run:
   mysql -u root -p < database/complete_setup.sql
   ```

4. **Configure Database**
   ```python
   # Update backend/app.py line 9:
   app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://username:password@localhost:3306/healthcare_db'
   ```

5. **Run the Application**
   ```bash
   python backend/app.py
   ```

6. **Access the Application**
   ```
   🌐 Open: http://localhost:5000
   ```

## 📁 Project Structure

```
healthcare-appointment-system/
├── 📁 backend/
│   ├── 🐍 app.py                    # Main Flask application
│   └── 📁 templates/                # HTML templates
│       ├── 🏠 base.html            # Base template
│       ├── 🏠 index.html           # Home page
│       ├── 📅 book.html            # Booking form
│       ├── 👀 view.html            # View appointments
│       └── 👨‍💼 admin.html           # Admin dashboard
├── 📁 database/
│   ├── 🗄️ complete_setup.sql       # Database setup script
│   └── 📋 config_instructions.txt   # Configuration guide
├── 📄 requirements.txt              # Python dependencies
├── 📄 .gitignore                    # Git ignore rules
├── 📄 LICENSE                       # MIT License
├── 📄 CONTRIBUTING.md               # Contribution guidelines
└── 📄 README.md                     # This file
```

## 🎯 Usage Examples

### **Booking an Appointment**
1. Navigate to `/book`
2. Fill in patient details
3. Select date and time
4. Submit form
5. Receive confirmation

### **Viewing Appointments**
1. Go to home page
2. Click "View Appointments"
3. Enter email address
4. View appointment history

### **Admin Management**
1. Access `/admin`
2. View real-time queue
3. Update appointment status
4. Monitor statistics

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Home page |
| `GET/POST` | `/book` | Book appointment |
| `GET` | `/view/<email>` | View patient appointments |
| `GET` | `/admin` | Admin dashboard |
| `POST` | `/admin/update_status/<id>` | Update appointment status |
| `GET` | `/api/queue` | Get real-time queue data |

## 🗄️ Database Schema

### **Patients Table**
- `id` - Primary key
- `name` - Patient full name
- `email` - Unique email address
- `phone` - Contact number
- `created_at` - Registration timestamp

### **Appointments Table**
- `id` - Primary key
- `patient_id` - Foreign key to patients
- `appointment_date` - Scheduled date
- `appointment_time` - Scheduled time
- `status` - scheduled/completed/cancelled
- `queue_position` - Position in queue
- `created_at` - Booking timestamp

## 🎨 Screenshots

### Home Page
![Home Page](https://via.placeholder.com/800x400/2c5aa0/ffffff?text=Home+Page)

### Booking Form
![Booking Form](https://via.placeholder.com/800x400/4a90e2/ffffff?text=Booking+Form)

### Admin Dashboard
![Admin Dashboard](https://via.placeholder.com/800x400/28a745/ffffff?text=Admin+Dashboard)

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/amazing-feature`)
3. **Commit your changes** (`git commit -m 'Add amazing feature'`)
4. **Push to the branch** (`git push origin feature/amazing-feature`)
5. **Open a Pull Request**

## 📝 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Flask** - Web framework
- **Bootstrap** - Frontend framework
- **Font Awesome** - Icons
- **MySQL** - Database system

## 📞 Support

If you encounter any issues or have questions:

- 📧 **Email**: support@healthcare-app.com
- 🐛 **Issues**: [GitHub Issues](https://github.com/yourusername/healthcare-appointment-system/issues)
- 📖 **Documentation**: [Wiki](https://github.com/yourusername/healthcare-appointment-system/wiki)

## 🚀 Future Enhancements

- [ ] 📧 Email notifications
- [ ] 📱 SMS reminders
- [ ] 🔐 User authentication
- [ ] 📊 Advanced analytics
- [ ] 🌐 Multi-language support
- [ ] 📅 Calendar integration

---

<div align="center">

**⭐ Star this repository if you found it helpful!**

Made with ❤️ for better healthcare management

</div>
