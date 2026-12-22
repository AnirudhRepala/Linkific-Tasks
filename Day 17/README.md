# Day 17 – Usability & Compatibility Testing

## Overview

This project focuses on usability, cross-browser compatibility, responsive design and accessibility testing of the demo web application (https://the-internet.herokuapp.com/).
The objective was to evaluate the application's usability, verify its behaviour across different browsers and screen sizes and identify accessibility issues.

## 1. Usability Testing

**Application:** The Internet – Herokuapp

**Testing performed:**
- Verified homepage layout and navigation.
- Tested the filter/search functionality.
- Checked the Two-Factor Authentication login flow.
- Verified successful login and logout.
- Tested empty and invalid login submissions.
- Observed the clarity of messages and instructions.

**Usability observations:**
- Homepage provides access to multiple examples.
- Search/filter functionality helps users locate specific examples.
- Login instructions and form fields are clearly displayed.
- Successful login displays a confirmation message.
- Invalid login displays an error message.
- The large number of links on the homepage may feel overwhelming to new users.

## 2. Cross-Browser Testing

Tested the application using the following browsers:

| Test Area | Chrome | Firefox | Safari | Edge |
|---|---|---|---|---|
| Homepage loading | Pass | Pass | Pass | Pass |
| Page layout | Pass | Pass | Pass | Pass |
| Search/filter | Pass | Pass | Pass | Pass |
| Login page | Pass | Pass | Pass | Pass |
| Login and logout flow | Pass | Checked | Checked | Pass |

**Observations:**
- The application loaded successfully in all four browsers.
- No major layout or rendering issues were observed.
- Search/filter and login pages were accessible across the tested browsers.
- Login and logout flows were verified in Chrome and Edge.

## 3. Responsive Testing

Responsive testing was performed using Chrome DevTools Device Toolbar.

| Device Type | Viewport Size | Result |
|---|---|---|
| Mobile | 375 × 667 | Pass |
| Mobile | 414 × 896 | Pass |
| Tablet | 768 × 1024 | Pass |
| Tablet Landscape | 1024 × 768 | Pass |
| Desktop | 1366 × 768 | Pass |
| Desktop | 1920 × 1080 | Pass |

**Observations:**
- Page content remained readable at the tested viewport sizes.
- No obvious horizontal overflow was observed.
- Layout adjusted across different screen sizes.
- Navigation and page elements remained accessible.

*Note: Testing was performed using browser-emulated viewport sizes.*

## 4. Accessibility Audit

Accessibility checks were performed with reference to WCAG 2.1 guidelines.

**Testing areas:**
- Keyboard navigation
- Screen-reader compatibility
- Colour contrast
- Image alternative text
- Form labels

**Findings:**

| Accessibility Check | Result | Observation |
|---|---|---|
| Keyboard navigation | Pass | Tab and Shift+Tab navigation worked, with visible focus indication. |
| Screen-reader compatibility | Partial | VoiceOver announced page content, but some controls had unclear or missing accessible names. |
| Colour contrast | Fail | Low-contrast light grey text was observed. |
| Image alt text | Fail | VoiceOver announced an image as unlabeled. |
| Form labels | Fail | Search field and selection control did not have clearly announced labels. |

**Additional accessibility issues identified:**
- Image without alternative text.
- Search field without an accessible label.
- Select list without a label.
- Icon button without an accessible name.
- Icon link without an accessible name.
- Insufficient colour contrast.
- Incorrect ARIA role.
- Incorrect heading order.

The application also provided a fixed version of the accessibility issues page, which displayed a message confirming that the listed issues were fixed.

**Conclusion:**

The audit identified accessibility improvements needed in image descriptions, form labels, colour contrast, and accessible names. This was a practical accessibility check, not a formal WCAG conformance certification.

## 5. Testing Checklists

### A. Usability Testing Checklist

- [x] Verify homepage layout and navigation.
- [x] Check search/filter functionality.
- [x] Verify login form usability.
- [x] Test successful login.
- [x] Test logout functionality.
- [x] Check empty and invalid login submissions.
- [x] Verify error and success messages.
- [x] Check clarity of instructions and labels.

### B. Cross-Browser Testing Checklist

- [x] Test website in Chrome.
- [x] Test website in Firefox.
- [x] Test website in Safari.
- [x] Test website in Edge.
- [x] Verify homepage loading.
- [x] Check page layout and rendering.
- [x] Verify search/filter functionality.
- [x] Check login page across browsers.
- [x] Verify login/logout flow in Chrome and Edge.

### C. Responsive Testing Checklist

- [x] Test mobile viewport at 375 × 667.
- [x] Test mobile viewport at 414 × 896.
- [x] Test tablet viewport at 768 × 1024.
- [x] Test tablet landscape at 1024 × 768.
- [x] Test desktop viewport at 1366 × 768.
- [x] Test desktop viewport at 1920 × 1080.
- [x] Check text readability.
- [x] Check layout alignment and element visibility.
- [x] Check for horizontal overflow.

### D. Accessibility Testing Checklist

- [x] Test keyboard navigation using Tab and Shift+Tab.
- [x] Verify visible keyboard focus.
- [x] Check screen-reader announcements using VoiceOver.
- [x] Check image alternative text.
- [x] Check form labels and accessible names.
- [x] Inspect colour contrast.
- [x] Review heading structure and ARIA roles.
- [x] Document identified accessibility issues.

## Tools Used

- Google Chrome
- Mozilla Firefox
- Apple Safari
- Microsoft Edge
- Chrome DevTools
- Apple VoiceOver

## Conclusion

Usability, cross-browser, responsive and accessibility testing were performed on The Internet demo application.

The testing helped identify usability observations, verify browser compatibility, evaluate responsive layouts and document accessibility issues.

This project provided practical experience in evaluating web application quality from usability, compatibility, responsiveness and accessibility perspectives.
