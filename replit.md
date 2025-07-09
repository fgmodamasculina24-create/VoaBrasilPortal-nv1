# Programa Voa Brasil - Government Portal

## Overview

This is a Flask-based web application for the "Programa Voa Brasil" (Voa Brasil Program), a Brazilian government initiative for social air transportation. The application serves as a government portal where citizens can register for the program and view available government programs.

## User Preferences

Preferred communication style: Simple, everyday language.
Font: "rawline", "Helvetica", "Arial", sans-serif for entire project.
Footer: Use exact gov.br footer template with dark blue background (#0a1f44).

## System Architecture

### Frontend Architecture
- **Template Engine**: Jinja2 templates with Flask
- **CSS Framework**: Tailwind CSS (loaded via CDN)
- **Icons**: Font Awesome 5.15.3
- **Fonts**: Rawline font from CDN
- **Responsive Design**: Mobile-first approach with responsive grid layouts

### Backend Architecture
- **Framework**: Flask (Python web framework)
- **Database ORM**: SQLAlchemy with Flask-SQLAlchemy extension
- **Session Management**: Flask's built-in session handling
- **Security**: Werkzeug for password hashing and proxy handling
- **Environment Configuration**: Environment variables for sensitive data

### Database Schema
- **Users Table**: Stores user account information (username, email, password_hash, full_name, phone, created_at)
- **Applications Table**: Stores program applications with foreign key to users (includes personal data like CPF, birth_date, education_level, city, state, status)
- **Relationships**: One-to-many relationship between Users and Applications

## Key Components

### Models (models.py)
- **User Model**: Implements Flask-Login's UserMixin for authentication
- **Application Model**: Stores program registration data with validation fields
- **Database Relations**: Proper foreign key relationships with backref

### Routes (routes.py)
- **Index Route**: Main landing page displaying program information
- **Program List Route**: Shows available government programs
- **Registration Route**: Handles user registration for the program with validation
- **Form Validation**: Email format validation, duplicate checking, date parsing

### Templates
- **Base Template**: Common layout with gov.br branding and navigation
- **Index Template**: Program overview with social sharing functionality
- **Registration Template**: Multi-field form for program application
- **Program List Template**: Grid display of available government programs

### Static Assets
- **Custom CSS**: Government branding with official colors and styling
- **JavaScript**: Form validation, social sharing, and interactive elements

## Data Flow

1. **User Registration Flow**:
   - User visits landing page → clicks registration → fills form → validates data → saves to database
   - Validation includes email format, required fields, and duplicate checking
   - Success redirects to confirmation, errors display flash messages

2. **Program Display Flow**:
   - Index page displays program information with social sharing options
   - Program list shows available government initiatives in card format
   - Static content with dynamic sharing functionality

## External Dependencies

### CDN Resources
- **Tailwind CSS**: For responsive styling and utility classes
- **Font Awesome**: For icons and visual elements
- **Rawline Font**: Official government font styling
- **Image Assets**: Unsplash for program imagery

### Python Packages
- **Flask**: Web framework and routing
- **Flask-SQLAlchemy**: Database ORM and management
- **Flask-Login**: User session management (imported but not fully implemented)
- **Werkzeug**: Security utilities and WSGI handling

### Third-party Integrations
- **Clarity Analytics**: Microsoft Clarity for user behavior tracking
- **Social Media APIs**: Sharing functionality for Facebook, Twitter, WhatsApp
- **Government Branding**: Official gov.br styling and logos

## Deployment Strategy

### Environment Configuration
- **Database**: Configurable via DATABASE_URL environment variable (defaults to SQLite)
- **Session Security**: SESSION_SECRET environment variable for session encryption
- **Debug Mode**: Enabled for development, should be disabled in production

### Production Considerations
- **Database**: Currently uses SQLite, should migrate to PostgreSQL for production
- **Security**: Session secret should be properly configured
- **Proxy Handling**: ProxyFix middleware configured for reverse proxy deployment
- **Database Pooling**: Connection pooling configured for better performance

### Deployment Settings
- **Host**: Configured to run on 0.0.0.0 for container deployment
- **Port**: Default port 5000
- **WSGI**: Ready for production WSGI server deployment
- **Static Files**: Served through Flask in development, should use CDN in production
- **Database**: PostgreSQL database configured and connected via DATABASE_URL

## Recent Changes (July 2025)
- **Database Integration**: Added PostgreSQL database support with proper connection configuration
- **User Management**: Implemented automatic default user creation for application submissions
- **Footer Update**: Replaced standard footer with official gov.br template using dark blue background (#0a1f44)
- **Font Configuration**: Applied "rawline", "Helvetica", "Arial", sans-serif font family across entire project
- **Footer Functionality**: Added JavaScript interactions for footer expand buttons, cookie settings, and social media links
- **Icon Fix**: Updated Font Awesome to version 6.4.0 to resolve icon display issues
- **Page Cleanup**: Removed /cadastro, /lista-programas, and /login pages as requested
- **Content Update**: Replaced registration buttons with contact information and government portal links

The application follows Brazilian government web standards with proper accessibility considerations and official branding guidelines.