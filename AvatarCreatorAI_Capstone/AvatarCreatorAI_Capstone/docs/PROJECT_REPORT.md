# Capstone Project Report: AvatarCreator AI

## 1. Abstract
AvatarCreator AI is a browser-based avatar customization studio intended to help users create a stylized digital identity. Users choose a preset, customize visual traits, preview changes instantly, and export the result as PNG or SVG.

## 2. Problem statement
Creating a consistent profile avatar can be difficult for users who lack illustration skills or design software. The project provides a simple guided interface for generating and exporting a customizable avatar.

## 3. Objectives
- Build a clean and responsive user interface.
- Provide immediate visual feedback for customization.
- Support several preset styles and appearance controls.
- Allow export in common image formats.
- Demonstrate a Python web server and JSON API endpoints.
- Keep saved configurations local by default.

## 4. Technology stack
- Frontend: HTML5, CSS3, JavaScript
- Backend: Python and Flask
- Browser storage: localStorage
- Image format: SVG vector illustration and PNG canvas export

## 5. System architecture
1. The browser requests `/` from Flask.
2. Flask serves the HTML template and static assets.
3. JavaScript manages the editor state and builds an SVG avatar from the selected options.
4. The preview updates immediately when an option changes.
5. PNG/SVG exports are generated in the browser.
6. Saved configurations are stored in browser localStorage.
7. Flask JSON endpoints expose application health, preset metadata and a demonstration feedback validator.

## 6. Core modules
- Preset manager
- Appearance editor
- SVG avatar renderer
- PNG/SVG export module
- Local gallery and storage module
- Flask API routes

## 7. Testing checklist
- [ ] App starts using `python app.py`.
- [ ] Home page loads at `http://127.0.0.1:5000`.
- [ ] All six presets change the avatar and background.
- [ ] Skin, hair, expression and accessory controls update the preview.
- [ ] Randomize changes several properties.
- [ ] PNG and SVG export files download.
- [ ] Save adds a creation to the gallery.
- [ ] Edit loads a saved avatar back into the studio.
- [ ] Delete removes a saved avatar.
- [ ] `/api/health` returns JSON with status `ok`.
- [ ] `/api/presets` returns a list of presets.
- [ ] Invalid empty feedback returns HTTP 400; valid feedback returns HTTP 201.
- [ ] Layout works on desktop and mobile widths.

## 8. Limitations
The included version creates stylized vector avatars rather than photorealistic images. It does not call an AI model, require an account, store creations on a server, or include production authentication.

## 9. Future scope
Integrate a generative image API through a secure backend, add accounts and database persistence, enable prompt-to-avatar generation, add moderation and rate limiting, and deploy the application.

## 10. Conclusion
The project demonstrates a complete, runnable web application with an interactive editor, client-side image export, local persistence and a Flask JSON API. It provides a foundation for future integration with a real image-generation model.
