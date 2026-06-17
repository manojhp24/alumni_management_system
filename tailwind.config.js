/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./templates/**/*.html",
    "./apps/**/templates/**/*.html",
    "./static/**/*.js",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Montserrat', 'sans-serif'],
      },
      colors: {
        mit: {
          blue: {
            light: "#f0f3ff",
            DEFAULT: "#2d3e94",
            dark: "#1f2b68",
          },
          orange: {
            light: "#fff3eb",
            DEFAULT: "#f16522",
            dark: "#c94b12",
          },
          green: {
            light: "#eefdf4",
            DEFAULT: "#0fa14b",
            dark: "#0a6f33",
          },
        },
        primary: {
          light: "#f0f3ff",
          DEFAULT: "#2d3e94",
          dark: "#1f2b68",
        },
        secondary: {
          light: "#fff3eb",
          DEFAULT: "#f16522",
          dark: "#c94b12",
        },
        accent: {
          light: "#eefdf4",
          DEFAULT: "#0fa14b",
          dark: "#0a6f33",
        },
      },
    },
  },
  plugins: [],
};
