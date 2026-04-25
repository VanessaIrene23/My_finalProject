nyondo-hardware/
│
├── app.py                          # Main Flask application
├── models.py                       # Database models
├── requirements.txt                # Python dependencies
├── .env                            # Environment variables
│
├── static/
│   ├── css/
│   │   └── style.css              # Custom styles
│   ├── js/
│   │   └── main.js                # JavaScript functions
│   └── images/
│       └── logo.png               # Company logo
│
├── templates/
│   ├── base.html                  # Base template (navbar, footer)
│   │
│   ├── public/                     # Public pages (no login required)
│   │   ├── index.html             # Home page
│   │   ├── products.html          # Products listing
│   │   ├── product_detail.html    # Single product view
│   │   ├── about.html             # About company
│   │   └── contact.html           # Contact page
│   │
│   ├── auth/                       # Authentication pages
│   │   ├── login.html             # Login page
│   │   ├── register.html          # Credit scheme registration
│   │   └── forgot_password.html   # Forgot password
│   │
│   ├── customer/                   # Customer-only pages
│   │   ├── dashboard.html         # Customer dashboard
│   │   ├── make_deposit.html      # Make a deposit
│   │   ├── deposit_history.html   # View all deposits
│   │   ├── request_pickup.html    # Request product pickup
│   │   ├── pickup_history.html    # View pickup history
│   │   └── profile.html           # Edit profile
│   │
│   ├── sales/                      # Sales pages
│   │   ├── cart.html              # Shopping cart
│   │   ├── checkout.html          # Checkout page
│   │   ├── receipt.html           # Order receipt
│   │   └── order_history.html     # Past orders
│   │
│   └── admin/                      # Admin-only pages
│       ├── dashboard.html         # Admin dashboard
│       ├── stock.html             # Stock management
│       ├── stock_add.html         # Add new product
│       ├── stock_edit.html        # Edit product
│       ├── sales.html             # View all sales
│       ├── customers.html         # Manage customers
│       ├── suppliers.html         # Manage suppliers
│       ├── deposits.html          # View all deposits
│       ├── reports.html           # Generate reports
│       └── settings.html          # System settings
│
├── instance/
│   └── nyondo.db                  # SQLite database (auto-created)
│
└── utils/                          # Helper functions (optional)
    ├── helpers.py                 # Utility functions
    └── decorators.py              # Custom decorators