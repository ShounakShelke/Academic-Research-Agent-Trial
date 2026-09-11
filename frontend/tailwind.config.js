/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        // Academic Research Agent Blue & Engineering Palette
        bluePrimary: {
          DEFAULT: '#1C3FE0',
          dark: '#5D78FF',
          deep: '#0C1F8F',
          soft: 'rgba(28,63,224,0.08)',
        },
        violetAgent: {
          DEFAULT: '#7057D9',
          dark: '#9A82FF',
        },
        cyanData: {
          DEFAULT: '#0891B2',
          dark: '#22C7E8',
        },
        greenVerify: {
          DEFAULT: '#168A5A',
          dark: '#38C98A',
        }
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
        mono: ['JetBrains Mono', 'monospace'],
        serif: ['Source Serif 4', 'serif'],
      }
    },
  },
  plugins: [],
}
