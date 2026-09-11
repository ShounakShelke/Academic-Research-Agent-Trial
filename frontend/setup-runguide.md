# 🚀 Academic Research Agent Frontend - Setup & Run Guide

Follow these instructions to set up, run, and explore the updated Academic Research Agent Frontend UI.

---

## 📋 Prerequisites
- **Node.js**: Version `v18.0.0` or higher ([Download Node.js](https://nodejs.org/))
- **npm** (included with Node.js) or **yarn** / **pnpm**

---

## 🛠️ Step-by-Step Setup Instructions

### 1. Open Terminal & Navigate to Frontend Folder
```bash
cd "C:\Users\HP\Desktop\Project XX20\frontend"
```

### 2. Install Project Dependencies
```bash
npm install
```

### 3. Run the Development Server
```bash
npm run dev
```

### 4. Access the Application
Open your web browser and navigate to:
```text
http://localhost:3000
```

---

## ⚙️ New Features & Interactive Capabilities

1. **`/models` Command & Custom LLM Management**:
   - Click the topbar **Model Badge** or type `/models` in the chat terminal to open the LLM management modal.
   - Choose between default models (*Claude 3.5 Sonnet*, *GPT-4o*, *Gemini 1.5 Pro*, *DeepSeek R1*) or click **Add Custom Model Provider**.
   - Enter your **Model Name**, **API Key**, and **Endpoint Base URL** (e.g. `https://api.groq.com/openai/v1` or `http://localhost:11434/v1`).
   - Your custom LLMs are automatically saved into `localStorage` and used for all agent query executions.

2. **Toggleable Research Context Panel**:
   - Click the **Panel Toggle** button in the topbar header next to the Sun/Moon theme toggle.
   - Smoothly open or close the right inspection panel to expand your workspace.

3. **Dynamic Chat Terminal with Slash Commands**:
   - Type `/` in the chat terminal input to trigger the slash command menu (`/models`, `/literature`, `/gap`, `/hypothesis`, `/eda`, `/experiment`, `/verify`, `/reproduce`).
   - Terminal logs display active LLM model tags, token usage metrics, latency, and collapsible tool call/reasoning blocks.

4. **Visually Superior Light & Dark Modes**:
   - High-contrast typography and pure white surfaces in Light Mode.
   - Engineering grid background (`bg-engineering-grid`) consistently rendered across all tabs.
