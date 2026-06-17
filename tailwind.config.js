/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./templates/**/*.html",
    "./apps/**/templates/**/*.html",
    "./static/**/*.js",
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          light: '#f0fdf4',
          DEFAULT: '#16a34a',
          dark: '#14532d',
        }
      }
    },
  },
  plugins: [],
}
