# Vue.js Frontend - Bridge Learning Hub

A modern, responsive Vue.js application for the Bridge Learning Hub authentication and learning platform.

## Project Structure

```
vue-app/
├── public/
│   └── index.html              # Main HTML template
├── src/
│   ├── main.js                 # Application entry point
│   ├── App.vue                 # Root component
│   ├── assets/                 # Static assets and styles
│   │   └── css/                # Organized CSS files
│   │       ├── global.css      # Global styles and utilities
│   │       ├── components/     # Component-specific styles
│   │       │   ├── App.css     # App navigation and layout
│   │       │   └── TabNavigation.css  # Tab interface styles
│   │       ├── views/          # View-specific styles
│   │       │   ├── auth-forms.css     # Login/Register shared styles
│   │       │   ├── Home.css           # Home page styles
│   │       │   ├── PlayFixedGame.css  # Play game tab styles
│   │       │   ├── LearnBidding.css   # Learn bidding tab styles
│   │       │   └── LearnCardPlay.css  # Learn card play tab styles
│   │       └── README.md       # CSS organization guide
│   ├── components/             # Reusable Vue components
│   │   ├── TabNavigation.vue   # Main tabbed interface
│   │   └── tabs/               # Tab content components
│   │       ├── PlayFixedGame.vue      # Play game functionality
│   │       ├── LearnBidding.vue       # Bidding lessons
│   │       └── LearnCardPlay.vue      # Card play lessons
│   ├── views/                  # Page-level components
│   │   ├── Home.vue           # Main dashboard (authenticated)
│   │   ├── Login.vue          # Login page
│   │   └── Register.vue       # Registration page
│   ├── router/                 # Vue Router configuration
│   │   └── index.js           # Route definitions and guards
│   └── stores/                 # Pinia state management
│       └── auth.js            # Authentication store
├── package.json               # Dependencies and scripts
├── vite.config.js            # Vite build configuration
└── README.md                 # This file
```

## Key Features

### 🎯 **Bridge Learning Platform**
- **Play Fixed Game**: Practice with pre-set bridge hands
- **Learn Bidding**: Interactive bidding lessons and conventions
- **Learn Card Play**: Declarer and defensive play techniques

### 🔐 **Authentication System**
- User registration and login
- JWT token-based authentication
- Protected routes and automatic redirects
- Persistent login state

### 🎨 **Modern UI/UX**
- Responsive design for all devices
- Clean, professional appearance
- Smooth animations and transitions
- Accessible color scheme and typography

## Technology Stack

- **Vue 3**: Latest Vue.js with Composition API
- **Vue Router 4**: Client-side routing with guards
- **Pinia**: Modern state management
- **Vite**: Fast build tool and dev server
- **Axios**: HTTP client for API communication

## Component Architecture

### **App.vue** (Root Component)
- Application shell with navigation
- Authentication state display
- Global layout structure

### **Views** (Page Components)
- **Home.vue**: Main authenticated dashboard
- **Login.vue**: User authentication form
- **Register.vue**: User registration form

### **Components** (Reusable)
- **TabNavigation.vue**: Tabbed interface for learning modules
- **tabs/**: Individual tab content components

### **Stores** (State Management)
- **auth.js**: Authentication state and API calls

## Styling Architecture

### **Modular CSS Organization**
- **Global**: Base styles and utilities
- **Components**: Component-specific styles
- **Views**: Page-specific styles
- **Separation of Concerns**: Each component imports its own styles

### **Design System**
- **Color Palette**: Blue theme with light grey background
- **Typography**: System fonts for readability
- **Spacing**: Consistent rem-based spacing
- **Responsive**: Mobile-first design approach

## State Management

### **Authentication Store** (`stores/auth.js`)
```javascript
const authStore = useAuthStore()

// State
authStore.user          // Current user object
authStore.token         // JWT token
authStore.isAuthenticated  // Boolean authentication status

// Actions
authStore.login(email, password)    // User login
authStore.register(userData)        // User registration  
authStore.logout()                  // User logout
authStore.fetchUser()              // Get current user
authStore.initializeAuth()         // Initialize auth state
```

## Routing

### **Route Configuration** (`router/index.js`)
- **Public Routes**: `/login`, `/register`
- **Protected Routes**: `/` (home dashboard)
- **Authentication Guards**: Automatic redirects based on auth state
- **Route Meta**: `requiresAuth` flag for protected routes

### **Navigation Flow**
```
Unauthenticated User:
/ → /login → (authenticate) → /

Authenticated User:
/login → / 
/register → /
```

## API Integration

### **HTTP Client** (Axios)
- Base URL configuration pointing to FastAPI backend
- Automatic token inclusion in headers
- Error handling for failed requests

### **API Endpoints**
- `POST /register` - User registration
- `POST /token` - User login
- `GET /users/me` - Get current user profile

## Development Workflow

### **Setup and Installation**
```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

### **Development Server**
- **URL**: `http://localhost:8080`
- **Hot Reload**: Automatic refresh on file changes
- **CORS**: Configured to work with backend on port 8000

## File Organization Principles

### **Single File Components (SFC)**
Each Vue component follows the SFC pattern:
```vue
<template>
  <!-- HTML template -->
</template>

<script setup>
  // Component logic using Composition API
</script>

<style scoped>
  /* Component-specific styles */
  @import '../assets/css/path/to/styles.css';
</style>
```

### **Composition API**
- Modern Vue 3 syntax
- Better TypeScript support
- Improved code organization
- Reactive data with `ref()` and `reactive()`

### **CSS Import Strategy**
- External CSS files for better organization
- Scoped styles to prevent conflicts
- Shared styles for common patterns
- Responsive design with mobile-first approach

## Bridge Learning Features

### **Play Fixed Game Tab**
- Multiple difficulty levels (Beginner, Intermediate, Advanced)
- Game statistics and progress tracking
- Recent games history
- Interactive game selection

### **Learn Bidding Tab**
- Structured lesson progression
- Convention learning (Stayman, Jacoby, Blackwood)
- Competitive bidding scenarios
- Practice modes and daily challenges
- Achievement system

### **Learn Card Play Tab**
- Declarer play techniques (Finesses, Safety plays)
- Defensive play skills (Leads, Signals, Counting)
- Interactive features (Simulator, Analyzer)
- Progress tracking with visual indicators

## Responsive Design

### **Breakpoints**
- **Desktop**: > 768px (full feature set)
- **Tablet**: 481px - 768px (adapted layout)
- **Mobile**: ≤ 480px (optimized for touch)

### **Mobile Optimizations**
- Touch-friendly button sizes
- Simplified navigation
- Readable text sizes
- Optimized tab interface

## Performance Considerations

### **Build Optimizations**
- Vite for fast development and building
- Tree shaking for smaller bundle sizes
- CSS extraction and minification
- Asset optimization

### **Runtime Performance**
- Vue 3's optimized reactivity system
- Lazy loading of tab components
- Efficient state management with Pinia
- Minimal re-renders with proper component structure

## Browser Support

- **Modern Browsers**: Chrome, Firefox, Safari, Edge
- **ES6+ Features**: Supported through Vite/Babel
- **CSS Grid and Flexbox**: Used for layouts
- **Progressive Enhancement**: Graceful degradation for older browsers

## Security Considerations

### **Authentication**
- JWT tokens stored in localStorage
- Automatic token cleanup on logout
- Route guards prevent unauthorized access

### **XSS Prevention**
- Vue's automatic HTML escaping
- Sanitized user input display
- No innerHTML usage with user data

## Future Enhancements

### **Planned Features**
- Real-time multiplayer bridge games
- Video tutorials integration
- Advanced statistics and analytics
- Social features (friends, tournaments)
- Offline mode support

### **Technical Improvements**
- TypeScript migration
- Unit test coverage
- E2E testing with Cypress
- PWA capabilities
- Internationalization (i18n)

## Development Guidelines

### **Code Style**
- Vue 3 Composition API preferred
- ESLint configuration for consistency
- Semantic HTML structure
- Accessible component design

### **Component Guidelines**
- Small, focused components
- Clear prop definitions
- Proper event handling
- Descriptive component names

### **CSS Guidelines**
- BEM methodology for class naming
- Mobile-first responsive design
- Consistent spacing and typography
- Minimal use of `!important`

## Troubleshooting

### **Common Issues**
- **CORS errors**: Ensure backend is running on port 8000
- **Authentication issues**: Check token storage and API endpoints
- **Routing problems**: Verify route guards and authentication state
- **Styling conflicts**: Check CSS specificity and scoped styles

### **Development Tools**
- Vue DevTools browser extension
- Vite's built-in error overlay
- Browser developer tools
- Network tab for API debugging

## Contributing

When adding new features:
1. Follow the existing file structure
2. Create appropriate CSS files in `assets/css/`
3. Use the Composition API
4. Add proper TypeScript annotations (future)
5. Test on multiple screen sizes
6. Update this README if adding new major features