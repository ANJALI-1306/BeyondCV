# BeyondCV Frontend

Modern React frontend for the BeyondCV AI Recruitment Platform.

## Tech Stack

- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **TailwindCSS** - Styling
- **Framer Motion** - Animations
- **React Router** - Routing
- **Axios** - HTTP client
- **React Query** - Data fetching and caching
- **Lucide React** - Icons
- **Recharts** - Charts
- **React Hook Form** - Form management
- **Zod** - Schema validation

## Getting Started

### Prerequisites

- Node.js 18+ 
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Create environment file:
```bash
cp .env.example .env
```

3. Start development server:
```bash
npm run dev
```

The app will be available at `http://localhost:5173`

### Build for Production

```bash
npm run build
```

## Project Structure

```
src/
├── components/       # Reusable UI components
│   ├── ui/          # Base UI components (Button, Card, etc.)
│   └── Layout.tsx   # Main layout component
├── pages/           # Page components
│   ├── Dashboard.tsx
│   ├── Ranking.tsx
│   ├── CandidateDetails.tsx
│   ├── JobUpload.tsx
│   ├── ResumeUpload.tsx
│   ├── Explainability.tsx
│   ├── Analytics.tsx
│   ├── Copilot.tsx
│   └── Settings.tsx
├── lib/             # Utility functions
│   ├── api.ts       # Axios configuration
│   └── utils.ts     # Helper functions
├── App.tsx          # Main app component
├── main.tsx         # Entry point
└── index.css        # Global styles
```

## Features

- **Dashboard** - Overview of recruitment metrics
- **Ranking** - AI-powered candidate ranking
- **Candidate Details** - Detailed candidate profiles
- **Job Upload** - Parse job descriptions
- **Resume Upload** - Parse candidate resumes
- **Explainability** - SHAP-based AI explanations
- **Analytics** - Recruitment analytics and insights
- **Copilot** - AI-powered recruitment assistant
- **Settings** - Platform configuration

## API Integration

The frontend connects to the FastAPI backend at the URL specified in `VITE_API_URL` environment variable.

## Styling

The app uses a custom dark theme with glassmorphism effects. Colors are defined in `index.css` using CSS custom properties.

## Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint
