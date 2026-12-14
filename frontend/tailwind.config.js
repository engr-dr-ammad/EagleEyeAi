/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './pages/**/*.{js,ts,jsx,tsx}',
    './components/**/*.{js,ts,jsx,tsx}',
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        // Intelligence command centre palette
        'eagle-dark': '#0a0e27',
        'eagle-darker': '#050812',
        'eagle-blue': '#0066ff',
        'eagle-cyan': '#00d9ff',
        'eagle-green': '#00ff88',
        'eagle-purple': '#9d00ff',
        'eagle-orange': '#ff6600',
      },
      backgroundImage: {
        'grid': 'linear-gradient(rgba(0, 102, 255, 0.1) 1px, transparent 1px), linear-gradient(90deg, rgba(0, 102, 255, 0.1) 1px, transparent 1px)',
      },
    },
  },
  plugins: [],
}
