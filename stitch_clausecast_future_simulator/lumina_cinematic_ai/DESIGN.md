---
name: Lumina Cinematic AI
colors:
  surface: '#0c1324'
  surface-dim: '#0c1324'
  surface-bright: '#33394c'
  surface-container-lowest: '#070d1f'
  surface-container-low: '#151b2d'
  surface-container: '#191f31'
  surface-container-high: '#23293c'
  surface-container-highest: '#2e3447'
  on-surface: '#dce1fb'
  on-surface-variant: '#bbc9cd'
  inverse-surface: '#dce1fb'
  inverse-on-surface: '#2a3043'
  outline: '#859397'
  outline-variant: '#3c494c'
  surface-tint: '#2fd9f4'
  primary: '#8aebff'
  on-primary: '#00363e'
  primary-container: '#22d3ee'
  on-primary-container: '#005763'
  inverse-primary: '#006877'
  secondary: '#d2bbff'
  on-secondary: '#3f008e'
  secondary-container: '#6001d1'
  on-secondary-container: '#c9aeff'
  tertiary: '#d3dcff'
  on-tertiary: '#002a78'
  tertiary-container: '#acbfff'
  on-tertiary-container: '#0045b9'
  error: '#ffb4ab'
  on-error: '#690005'
  error-container: '#93000a'
  on-error-container: '#ffdad6'
  primary-fixed: '#a2eeff'
  primary-fixed-dim: '#2fd9f4'
  on-primary-fixed: '#001f25'
  on-primary-fixed-variant: '#004e5a'
  secondary-fixed: '#eaddff'
  secondary-fixed-dim: '#d2bbff'
  on-secondary-fixed: '#25005a'
  on-secondary-fixed-variant: '#5a00c6'
  tertiary-fixed: '#dbe1ff'
  tertiary-fixed-dim: '#b4c5ff'
  on-tertiary-fixed: '#00174b'
  on-tertiary-fixed-variant: '#003ea8'
  background: '#0c1324'
  on-background: '#dce1fb'
  surface-variant: '#2e3447'
typography:
  display-lg:
    fontFamily: Geist
    fontSize: 64px
    fontWeight: '700'
    lineHeight: 72px
    letterSpacing: -0.04em
  display-lg-mobile:
    fontFamily: Geist
    fontSize: 40px
    fontWeight: '700'
    lineHeight: 48px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Geist
    fontSize: 32px
    fontWeight: '600'
    lineHeight: 40px
    letterSpacing: -0.02em
  body-lg:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: '400'
    lineHeight: 28px
    letterSpacing: 0em
  body-md:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
    letterSpacing: 0em
  label-caps:
    fontFamily: JetBrains Mono
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.1em
  code-sm:
    fontFamily: JetBrains Mono
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 8px
  container-max: 1440px
  gutter: 24px
  margin-mobile: 20px
  margin-desktop: 64px
  stack-gap: 16px
---

## Brand & Style
The design system is built on a narrative of **Cosmic Intelligence**. It moves away from the static, dry nature of enterprise software toward a cinematic, immersive experience that feels "alive" and "predictive." The target audience is high-level visionaries and technical leads who expect a tool that feels as advanced as the AI models it hosts.

The visual style is a hybrid of **Glassmorphism** and **High-Tech Minimalism**. It utilizes deep spatial depth, layered translucency, and light-emitting elements to simulate a holographic interface floating in a void. Every interaction should feel like manipulating light and data streams rather than clicking buttons on a page.

## Colors
The palette is rooted in the "Deep Space" (#020617) foundation, providing an infinite canvas for high-contrast accents. 

- **Primary (Electric Cyan):** Used for critical data points, active states, and "neural" pathways. It represents the spark of AI insight.
- **Secondary (Deep Purple):** Used for background "energy orbs" and ambient depth. It softens the interface and adds a premium, mysterious quality.
- **Tertiary (Glowing Blue):** Used for secondary actions and structural highlights.
- **Surface Strategy:** Backgrounds are never solid. They utilize subtle radial gradients and "neural data streams" (ultra-thin, moving lines) to maintain a sense of motion.

## Typography
This design system employs a tiered typographic strategy to emphasize its technical and premium nature. 

1. **Geist** is used for high-impact display and headlines, offering a sharp, technical geometry that feels engineered.
2. **Inter** provides high legibility for complex data descriptions and body copy.
3. **JetBrains Mono** is utilized for labels and metadata to lean into the "AI-generated" and "Developer-centric" aesthetic.

Hierarchy is established through tight letter-spacing on large headings and generous line-height on body text to maintain an airy, sophisticated feel.

## Layout & Spacing
The layout follows a **Fluid Glass Grid**. Containers do not have hard edges but are defined by light-refraction and backdrop blurs. 

- **Desktop:** A 12-column grid with wide margins (64px) to allow the "Deep Space" background to frame the content.
- **Floating Elements:** Content cards should feel decoupled from the background, often using asymmetrical offsets to suggest they are floating in a 3D space.
- **Rhythm:** Use an 8px base unit. Component internal padding should be generous (24px+) to prevent the "claustrophobic" feel of traditional enterprise apps.

## Elevation & Depth
Depth is the core differentiator of this design system. It is achieved through **Optical Refraction** rather than standard shadows.

1. **Backdrop Blur:** All interactive surfaces must use a high-density blur (minimum 20px) to simulate frosted glass.
2. **Inner Glow:** Instead of drop shadows, use a 1px internal border (stroke) with a gradient: top-left (Primary/60% opacity) to bottom-right (Primary/0% opacity). This creates a "light-catching" edge.
3. **Z-Axis Layers:** 
   - *Level 0:* Deep space background with animated glowing orbs.
   - *Level 1:* Main content glass panels.
   - *Level 2:* Hovered states and modals with increased saturation and brightness.
4. **Environment:** Use subtle radial gradients of Secondary (#7c3aed) at 10% opacity in corners to suggest a lens flare effect.

## Shapes
The shape language is "Soft-Tech." It avoids the extreme roundness of consumer apps but shuns the sharpness of old-school tech. 

- **Containers:** 16px (1rem) base radius.
- **Interactive Elements:** Buttons and inputs use a consistent 12px radius to feel ergonomic yet precise.
- **Abstract Shapes:** Background "Neural Orbs" should be perfectly circular with 100px+ blurs to ensure they feel like light, not objects.

## Components
- **Glass Buttons:** Primary buttons are semi-transparent with a high-saturation Electric Cyan inner glow. On hover, the "glow" should expand slightly via a subtle box-shadow with a high spread and low opacity.
- **Neural Inputs:** Field borders are invisible or 10% white until focused. Upon focus, a 1px Electric Cyan line "draws" itself around the field, accompanied by a subtle pulse.
- **Insight Cards:** Use a thin 1px border. The header of the card should have a 5% opacity tint of the Primary color to distinguish it from the body.
- **Data Streams:** Lists do not use horizontal dividers. Instead, use a vertical "light-pipe" (a 2px wide gradient line) on the left of the active list item.
- **Holographic Chips:** Used for status. They should have a "Glass-Pill" appearance with a subtle color tint corresponding to the status (e.g., Cyan for active, Purple for processing).
- **Predictive HUD:** A floating sidebar component that uses `backdrop-filter: saturate(150%) blur(30px)` to pull focus from the background.