/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  darkMode: 'class', // Enable class-based dark mode
  theme: {
    extend: {
      colors: {
        whatsapp: {
          teal: {
            DEFAULT: '#00a884',
            dark: '#005c4b',
            light: '#53bdeb'
          },
          green: {
            DEFAULT: '#25d366',
            dark: '#128c7e',
            light: '#d9fdd3'
          },
          bg: {
            light: '#efeae2',
            dark: '#0b141a'
          },
          chat: {
            incoming: {
              light: '#ffffff',
              dark: '#202c33'
            },
            outgoing: {
              light: '#d9fdd3',
              dark: '#005c4b'
            }
          },
          text: {
            primary: {
              light: '#111b21',
              dark: '#e9edef'
            },
            secondary: {
              light: '#667781',
              dark: '#8696a0'
            }
          },
          border: {
            light: '#e9edef',
            dark: '#222e35'
          }
        }
      },
      fontFamily: {
        sans: ['Segoe UI', 'Helvetica Neue', 'Helvetica', 'Arial', 'sans-serif'],
      },
      backgroundImage: {
        'whatsapp-pattern-light': "url('https://user-images.githubusercontent.com/15075759/28719144-86dc0f70-73b1-11e7-911d-60d70fcded21.png')",
        'whatsapp-pattern-dark': "url('https://user-images.githubusercontent.com/15075759/28719144-86dc0f70-73b1-11e7-911d-60d70fcded21.png')"
      }
    },
  },
  plugins: [],
}
