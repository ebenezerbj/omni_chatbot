# Amantin and Kasei Community Bank Ltd - Brand Style Guide

## Brand Identity
**Full Name:** Amantin and Kasei Community Bank Ltd
**Industry:** Community Banking & Financial Services
**Brand Personality:** Professional, Trustworthy, Modern, Community-Focused

## Brand Colors

### Primary Colors
- **Primary Bank Blue:** `#1e4a6b` - Main brand color for headers, primary buttons, and key elements
- **Secondary Bank Gold:** `#d4af37` - Accent color for highlights, hover states, and premium features
- **Tertiary Bank Green:** `#2d5a3d` - Supporting color for success states and trust indicators

### Supporting Colors
- **Accent Teal:** `#4a9b9b` - Modern digital accent for interactive elements
- **Light Bank Gray:** `#f5f7fa` - Background color for cards and sections
- **Medium Bank Gray:** `#6c7b88` - Secondary text color
- **Dark Bank Blue:** `#0f2537` - Deep emphasis color for important text

### Brand Gradients
- **Primary Gradient:** `linear-gradient(135deg, #1e4a6b 0%, #4a9b9b 100%)`
- **Secondary Gradient:** `linear-gradient(135deg, #1e4a6b 0%, #2d5a3d 100%)`
- **Navbar Gradient:** `linear-gradient(135deg, #1e4a6b 0%, #0f2537 100%)`

## CSS Classes

### Text Colors
- `.text-bank-blue` - Primary bank blue text
- `.text-bank-gold` - Secondary gold accent text  
- `.text-bank-green` - Tertiary green text
- `.text-bank-teal` - Accent teal text
- `.text-bank-gray` - Medium gray text

### Component Styles
- `.stat-card` - Dashboard statistic cards with gradient background
- `.quick-action-card` - Interactive action cards with hover effects
- `.navbar` - Navigation bar with brand gradient
- `.btn-primary` - Primary bank blue buttons
- `.btn-secondary` - Gold accent buttons

## Usage Guidelines

### Typography
- Use 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif font stack
- Maintain proper heading hierarchy (h1 > h2 > h3)
- Use `.text-primary` class for primary blue headings

### Spacing & Layout
- Use Bootstrap's margin and padding utilities
- Maintain consistent border-radius: 8px (small), 12px (medium), 16px (large)
- Apply appropriate box-shadows for depth

### Interactive Elements
- Include smooth transitions (0.3s ease)
- Use subtle hover effects (transform: translateY(-2px))
- Maintain accessibility with proper ARIA labels

### Color Application
1. **Primary Blue** - Main navigation, primary buttons, important headings
2. **Gold** - Accent elements, hover states, call-to-action highlights
3. **Green** - Success states, positive indicators, secondary actions
4. **Teal** - Modern digital elements, info states, progressive enhancement

## File Locations
- Main brand CSS: `/app/static/css/admin-brand.css`
- Admin templates: `/app/templates/admin/`
- Brand logo: `/app/static/amantin_logo.png`

## Implementation Notes
- All admin templates should include the `admin-brand.css` file
- Use CSS custom properties (variables) for consistent color application
- Maintain responsive design principles for mobile compatibility
- Test color contrast for accessibility compliance
