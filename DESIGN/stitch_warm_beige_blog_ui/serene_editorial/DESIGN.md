---
name: Serene Editorial
colors:
  surface: '#fbfbe2'
  surface-dim: '#dbdcc3'
  surface-bright: '#fbfbe2'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f5f5dc'
  surface-container: '#efefd7'
  surface-container-high: '#eaead1'
  surface-container-highest: '#e4e4cc'
  on-surface: '#1b1d0e'
  on-surface-variant: '#4c4540'
  inverse-surface: '#303221'
  inverse-on-surface: '#f2f2d9'
  outline: '#7e766f'
  outline-variant: '#cfc5bd'
  surface-tint: '#645d58'
  primary: '#332e29'
  on-primary: '#ffffff'
  primary-container: '#4a443f'
  on-primary-container: '#bab1ab'
  inverse-primary: '#cec5be'
  secondary: '#695c4e'
  on-secondary: '#ffffff'
  secondary-container: '#eeddca'
  on-secondary-container: '#6d6152'
  tertiary: '#2e2f32'
  on-tertiary: '#ffffff'
  tertiary-container: '#444548'
  on-tertiary-container: '#b3b2b6'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#ebe1da'
  primary-fixed-dim: '#cec5be'
  on-primary-fixed: '#1f1b17'
  on-primary-fixed-variant: '#4c4641'
  secondary-fixed: '#f1e0cd'
  secondary-fixed-dim: '#d5c4b2'
  on-secondary-fixed: '#231a0f'
  on-secondary-fixed-variant: '#504537'
  tertiary-fixed: '#e3e2e5'
  tertiary-fixed-dim: '#c6c6c9'
  on-tertiary-fixed: '#1a1c1e'
  on-tertiary-fixed-variant: '#46474a'
  background: '#fbfbe2'
  on-background: '#1b1d0e'
  surface-variant: '#e4e4cc'
typography:
  h1:
    fontFamily: Newsreader
    fontSize: 48px
    fontWeight: '600'
    lineHeight: '1.1'
    letterSpacing: -0.02em
  h2:
    fontFamily: Newsreader
    fontSize: 32px
    fontWeight: '500'
    lineHeight: '1.2'
    letterSpacing: -0.01em
  h3:
    fontFamily: Newsreader
    fontSize: 24px
    fontWeight: '500'
    lineHeight: '1.3'
    letterSpacing: '0'
  body-lg:
    fontFamily: Work Sans
    fontSize: 20px
    fontWeight: '400'
    lineHeight: '1.6'
    letterSpacing: '0'
  body-md:
    fontFamily: Work Sans
    fontSize: 16px
    fontWeight: '400'
    lineHeight: '1.6'
    letterSpacing: '0'
  label-caps:
    fontFamily: Work Sans
    fontSize: 12px
    fontWeight: '600'
    lineHeight: '1.0'
    letterSpacing: 0.1em
rounded:
  sm: 0.125rem
  DEFAULT: 0.25rem
  md: 0.375rem
  lg: 0.5rem
  xl: 0.75rem
  full: 9999px
spacing:
  unit: 8px
  container-max-width: 1120px
  article-max-width: 720px
  gutter: 32px
  section-padding: 80px
  stack-sm: 12px
  stack-md: 24px
  stack-lg: 48px
---

## Brand & Style

The design system is centered on the concept of "Digital Slow Living." It targets an audience that values long-form reading, intellectual depth, and a calm browsing experience. The emotional response should be one of tranquility, warmth, and focused attention, moving away from the high-stimulation patterns of traditional social media.

The visual style is a blend of **Minimalism** and **Soft Editorial**. It leverages heavy whitespace to give content room to breathe, while the warm color palette prevents the interface from feeling clinical or cold. It avoids heavy ornamentation, relying instead on high-quality typography and subtle tonal shifts to communicate hierarchy.

## Colors

The palette is anchored by a warm cream base that reduces eye strain compared to pure white. 

- **Background & Surface:** The primary canvas uses `#F9F9F0`, with `#F5F5DC` (Cream) reserved for card elements and containers to create a soft, low-contrast layering effect.
- **Text & Brand:** The primary text color is a deep charcoal-brown (`#4A443F`), providing high legibility without the harshness of pure black. 
- **Accents:** A muted taupe-brown (`#8C7E6E`) is used for secondary information and interactive states, while a subtle oat-colored accent (`#E0DCC8`) provides soft borders and divider lines.

## Typography

This design system utilizes a classic serif/sans-serif pairing to create a literary feel. 

- **Headlines:** `Newsreader` is used for all headings. Its organic curves and variable widths evoke the feel of a premium printed journal. It should be typeset with tight tracking and generous line heights.
- **Body:** `Work Sans` provides a clean, stable foundation for reading. The 1.6 line height is critical for maintaining readability across long articles.
- **Labels:** Small caps with increased letter spacing should be used for metadata like categories, dates, and reading time to distinguish them from the narrative flow.

## Layout & Spacing

The layout philosophy follows a **Fixed Center-Aligned Grid** for readability. 

- **Rhythm:** A base 8px unit governs all spacing. Vertical margins between paragraphs and sections are intentionally oversized to reinforce the minimal aesthetic.
- **Reading Well:** Article content is restricted to a narrow 720px column to ensure optimal line lengths (60-75 characters).
- **Margins:** Page margins should never drop below 32px on desktop and 20px on mobile to maintain the "frame" effect of the warm background.

## Elevation & Depth

This design system avoids traditional drop shadows in favor of **Tonal Layering** and **Low-Contrast Outlines**. 

Depth is communicated through color blocks rather than physical metaphors. A card or a modal sits on the background not by casting a shadow, but by transitioning from the page background (`#F9F9F0`) to the surface color (`#F5F5DC`). 

When a distinction is required for interactive elements, a 1px solid border using the accent color (`#E0DCC8`) should be used. For hover states, a subtle shift in background color or a slightly thicker border is preferred over any elevation change.

## Shapes

The shape language is **Soft** but disciplined. 

All containers, buttons, and input fields use a consistent 0.25rem (4px) corner radius. This slight rounding takes the "edge" off the design, making it feel more organic and less technical, without becoming overly bubbly or playful. 

Images within articles should also follow this 4px rounding to maintain a cohesive visual rhythm with the UI components.

## Components

- **Buttons:** Use a "Ghost-First" approach. Primary buttons have a solid `#4A443F` background with `#F5F5DC` text. Secondary buttons are outlined with a 1px border. There are no gradients or shadows.
- **Cards:** Containers for blog posts should have no borders and no shadows. Use a subtle background fill of `#F5F5DC` against the `#F9F9F0` page. Padding within cards should be generous (min 32px).
- **Lists:** Simple, clean list items separated by a 1px horizontal line (`#E0DCC8`). Avoid bullets; use indentation or typography weight to indicate hierarchy.
- **Inputs:** Minimalist text fields with only a bottom border of 1px. Upon focus, the border transitions to the primary text color (`#4A443F`). Labels should be small-cap Work Sans positioned above the field.
- **Chips/Tags:** Small, pill-shaped containers with a background of `#E0DCC8` and no border. Used sparingly for category tags.
- **Progress Bar:** A thin, 2px reading progress bar at the top of the viewport in `#8C7E6E`, appearing only on scroll.