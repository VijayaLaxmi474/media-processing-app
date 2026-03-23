# Media Processing App

##  Project Description

This is a simple web application that allows users to process media files using a backend API.

Users can:

* Generate video thumbnails
* Compress videos
* Extract audio from videos

---

##  Tech Stack

* Frontend: HTML, JavaScript
* Backend: FastAPI (Python)
* Deployment:

  * Frontend: Netlify
  * Backend: Render

---

##  Live Demo

Frontend:https://meek-griffin-522d9e.netlify.app/
Backend API: https://media-processing-app.onrender.com/docs

---

##  How to Run Locally

### 1. Clone the repo

```bash
git clone https://github.com/VijayaLaxmi474/media-frontend.git
cd media-frontend
```

### 2. Open frontend

Just open `index.html` in browser

---

## 🔗 API Example

POST /process

Request:

```json
{
  "url": "https://example.com/video.mp4",
  "operation": "thumbnail"
}
```

Response:

```json
{
  "status": "success",
  "output_url": "https://example.com/output.jpg"
}
---

##  Author

Vijaya Laxmi
