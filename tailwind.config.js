/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./*.html"],
  theme: {
    extend: {
      colors: {
        dteal: "#1a4142",
        theading: "#1b4445",
        glight: "#74cf4f",
        gdark: "#288432",
        tteal: "#325758",
      },
      fontFamily: {
        ubuntu: ["Ubuntu", "sans-serif"],
        exo: ['"Exo 2"', "sans-serif"],
        poppins: ["Poppins", "sans-serif"],
      },
    },
  },
  plugins: [],
};
