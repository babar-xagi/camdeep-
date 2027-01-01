# 🖥️ CAMDEEP frontend

SvelteKit app for the CAMDEEP public site. It talks to the Django-Bolt API.

![CAMDEEP homepage](../doc/images/home.png)

## 🧰 Stack

| Tool | Role |
| --- | --- |
| SvelteKit 3 | File-based routes in `src/routes` |
| Svelte 5 | Components and runes such as `$state` |
| Tailwind CSS 4 | Design tokens and shared classes in `src/app.css` |
| Vite | Dev server and production build |
| TypeScript | Types and `svelte-check` |

Local imports use the `#lib` alias, for example `#lib/api` and `#lib/auth`.

## ▶️ Run

Start the API first from the repository root:

```bash
python manage.py runbolt --dev
```

Then start the website:

```bash
npm install
npm run dev -- --host 127.0.0.1 --port 5173
```

Open http://127.0.0.1:5173

Set `PUBLIC_API_URL` if the API is not at `http://127.0.0.1:8000/api`.

## 🗺️ Pages

| Route | Screen |
| --- | --- |
| `/` | Homepage |
| `/about` | Vision, mission, founder |
| `/skills` | Seven skill cards |
| `/programs` | Published classroom programs |
| `/schools` | Partner schools with a signed MOU |
| `/resources` | Worksheets and guides |
| `/blog` | Published notes |
| `/faq` | Expandable questions |
| `/contact` | Contact form |
| `/login` and `/register` | Account access |
| `/profile` | Logged-in student dashboard |
| `/certificates` | Public certificate check |

![Skills](../doc/images/skills.png)

![Student profile](../doc/images/profile.png)

## 🧪 Checks

```bash
npm run check
npm run build
```

## 📚 More docs

- [Project README](../README.md)
- [User guide](../doc/USER_GUIDE.md)
- [Developer guide](../doc/DEVELOPER_GUIDE.md)
- [Architecture](../doc/ARCHITECTURE.md)
- [API reference](../doc/API_REFERENCE.md)
