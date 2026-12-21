// Admin Pro Plus — Tailwind theme v1.0.0 (generated)
// يتطلب استيراد tokens.css في الملف الرئيسي للتطبيق
/** @type {import('tailwindcss').Config} */
module.exports = {
  "darkMode": [
    "selector",
    "[data-theme^=\"dark\"]"
  ],
  "theme": {
    "extend": {
      "colors": {
        "blue": {
          "50": "var(--blue-50)",
          "100": "var(--blue-100)",
          "200": "var(--blue-200)",
          "300": "var(--blue-300)",
          "400": "var(--blue-400)",
          "500": "var(--blue-500)",
          "600": "var(--blue-600)",
          "700": "var(--blue-700)",
          "800": "var(--blue-800)",
          "900": "var(--blue-900)",
          "950": "var(--blue-950)"
        },
        "orange": {
          "50": "var(--orange-50)",
          "100": "var(--orange-100)",
          "200": "var(--orange-200)",
          "300": "var(--orange-300)",
          "400": "var(--orange-400)",
          "500": "var(--orange-500)",
          "600": "var(--orange-600)",
          "700": "var(--orange-700)",
          "800": "var(--orange-800)",
          "900": "var(--orange-900)",
          "950": "var(--orange-950)"
        },
        "green": {
          "50": "var(--green-50)",
          "100": "var(--green-100)",
          "200": "var(--green-200)",
          "300": "var(--green-300)",
          "400": "var(--green-400)",
          "500": "var(--green-500)",
          "600": "var(--green-600)",
          "700": "var(--green-700)",
          "800": "var(--green-800)",
          "900": "var(--green-900)",
          "950": "var(--green-950)"
        },
        "red": {
          "50": "var(--red-50)",
          "100": "var(--red-100)",
          "200": "var(--red-200)",
          "300": "var(--red-300)",
          "400": "var(--red-400)",
          "500": "var(--red-500)",
          "600": "var(--red-600)",
          "700": "var(--red-700)",
          "800": "var(--red-800)",
          "900": "var(--red-900)",
          "950": "var(--red-950)"
        },
        "navy": {
          "50": "var(--navy-50)",
          "100": "var(--navy-100)",
          "200": "var(--navy-200)",
          "300": "var(--navy-300)",
          "400": "var(--navy-400)",
          "500": "var(--navy-500)",
          "600": "var(--navy-600)",
          "700": "var(--navy-700)",
          "800": "var(--navy-800)",
          "900": "var(--navy-900)",
          "950": "var(--navy-950)"
        },
        "neutral": {
          "50": "var(--neutral-50)",
          "100": "var(--neutral-100)",
          "200": "var(--neutral-200)",
          "300": "var(--neutral-300)",
          "400": "var(--neutral-400)",
          "500": "var(--neutral-500)",
          "600": "var(--neutral-600)",
          "700": "var(--neutral-700)",
          "800": "var(--neutral-800)",
          "900": "var(--neutral-900)",
          "950": "var(--neutral-950)"
        },
        "white": "var(--white)",
        "black": "var(--black)",
        "bg-canvas": "var(--bg-canvas)",
        "bg-surface": "var(--bg-surface)",
        "bg-surface-raised": "var(--bg-surface-raised)",
        "bg-subtle": "var(--bg-subtle)",
        "bg-muted": "var(--bg-muted)",
        "bg-inverse": "var(--bg-inverse)",
        "bg-brand": "var(--bg-brand)",
        "bg-brand-soft": "var(--bg-brand-soft)",
        "text-primary": "var(--text-primary)",
        "text-secondary": "var(--text-secondary)",
        "text-muted": "var(--text-muted)",
        "text-inverse": "var(--text-inverse)",
        "text-on-action": "var(--text-on-action)",
        "text-link": "var(--text-link)",
        "text-brand": "var(--text-brand)",
        "border-subtle": "var(--border-subtle)",
        "border-default": "var(--border-default)",
        "border-strong": "var(--border-strong)",
        "border-focus": "var(--border-focus)",
        "action-primary": "var(--action-primary)",
        "action-primary-hover": "var(--action-primary-hover)",
        "action-primary-active": "var(--action-primary-active)",
        "action-secondary": "var(--action-secondary)",
        "action-secondary-hover": "var(--action-secondary-hover)",
        "text-on-secondary": "var(--text-on-secondary)",
        "action-ghost-hover": "var(--action-ghost-hover)",
        "action-disabled": "var(--action-disabled)",
        "text-disabled": "var(--text-disabled)",
        "success-fg": "var(--success-fg)",
        "success-bg": "var(--success-bg)",
        "success-border": "var(--success-border)",
        "success-solid": "var(--success-solid)",
        "warning-fg": "var(--warning-fg)",
        "warning-bg": "var(--warning-bg)",
        "warning-border": "var(--warning-border)",
        "warning-solid": "var(--warning-solid)",
        "danger-fg": "var(--danger-fg)",
        "danger-bg": "var(--danger-bg)",
        "danger-border": "var(--danger-border)",
        "danger-solid": "var(--danger-solid)",
        "info-fg": "var(--info-fg)",
        "info-bg": "var(--info-bg)",
        "info-border": "var(--info-border)",
        "info-solid": "var(--info-solid)",
        "cat-training": "var(--cat-training)",
        "cat-training-fg": "var(--cat-training-fg)",
        "cat-training-bg": "var(--cat-training-bg)",
        "cat-certificate": "var(--cat-certificate)",
        "cat-certificate-fg": "var(--cat-certificate-fg)",
        "cat-certificate-bg": "var(--cat-certificate-bg)",
        "cat-event": "var(--cat-event)",
        "cat-event-fg": "var(--cat-event-fg)",
        "cat-event-bg": "var(--cat-event-bg)",
        "cat-consulting": "var(--cat-consulting)",
        "cat-consulting-fg": "var(--cat-consulting-fg)",
        "cat-consulting-bg": "var(--cat-consulting-bg)"
      },
      "fontFamily": {
        "sans": [
          "Hacen Saudi Arabia",
          "Segoe UI",
          "Tahoma",
          "Geeza Pro",
          "Arial",
          "sans-serif"
        ]
      },
      "fontSize": {
        "display-1": [
          "3.5rem",
          {
            "lineHeight": "1.25",
            "fontWeight": "800"
          }
        ],
        "display-2": [
          "2.75rem",
          {
            "lineHeight": "1.3",
            "fontWeight": "800"
          }
        ],
        "h1": [
          "2.25rem",
          {
            "lineHeight": "1.35",
            "fontWeight": "800"
          }
        ],
        "h2": [
          "1.75rem",
          {
            "lineHeight": "1.4",
            "fontWeight": "800"
          }
        ],
        "h3": [
          "1.375rem",
          {
            "lineHeight": "1.45",
            "fontWeight": "800"
          }
        ],
        "h4": [
          "1.125rem",
          {
            "lineHeight": "1.5",
            "fontWeight": "800"
          }
        ],
        "body-lg": [
          "1.125rem",
          {
            "lineHeight": "1.8",
            "fontWeight": "400"
          }
        ],
        "body": [
          "1rem",
          {
            "lineHeight": "1.75",
            "fontWeight": "400"
          }
        ],
        "body-sm": [
          "0.875rem",
          {
            "lineHeight": "1.7",
            "fontWeight": "400"
          }
        ],
        "label": [
          "0.875rem",
          {
            "lineHeight": "1.4",
            "fontWeight": "800"
          }
        ],
        "caption": [
          "0.75rem",
          {
            "lineHeight": "1.6",
            "fontWeight": "400"
          }
        ]
      },
      "spacing": {
        "0": "0rem",
        "0.5": "0.125rem",
        "1": "0.25rem",
        "2": "0.5rem",
        "3": "0.75rem",
        "4": "1rem",
        "5": "1.25rem",
        "6": "1.5rem",
        "8": "2rem",
        "10": "2.5rem",
        "12": "3rem",
        "16": "4rem",
        "20": "5rem",
        "24": "6rem",
        "32": "8rem"
      },
      "borderRadius": {
        "none": "0px",
        "xs": "4px",
        "sm": "8px",
        "md": "12px",
        "lg": "16px",
        "xl": "24px",
        "2xl": "32px",
        "full": "9999px",
        "leaf-sm": "4px 12px",
        "leaf-md": "4px 20px",
        "leaf-lg": "6px 32px",
        "leaf-xl": "8px 48px"
      },
      "boxShadow": {
        "xs": "var(--shadow-xs)",
        "sm": "var(--shadow-sm)",
        "md": "var(--shadow-md)",
        "lg": "var(--shadow-lg)",
        "xl": "var(--shadow-xl)"
      },
      "screens": {
        "sm": "640px",
        "md": "768px",
        "lg": "1024px",
        "xl": "1280px",
        "2xl": "1536px"
      },
      "transitionDuration": {
        "instant": "80ms",
        "fast": "140ms",
        "base": "220ms",
        "slow": "340ms",
        "slower": "520ms"
      },
      "transitionTimingFunction": {
        "standard": "cubic-bezier(.2,0,0,1)",
        "emphasized": "cubic-bezier(.3,0,0,1.1)",
        "exit": "cubic-bezier(.4,0,1,1)"
      },
      "zIndex": {
        "base": "0",
        "dropdown": "1000",
        "sticky": "1100",
        "overlay": "1200",
        "modal": "1300",
        "toast": "1400",
        "tooltip": "1500"
      }
    }
  }
};
