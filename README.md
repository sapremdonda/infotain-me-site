# Infotain Me website

Public pages for the Infotain Me app by Donda Softworks, served with GitHub Pages:

- `/privacy/`: Privacy Policy
- `/terms/`: Terms of Service
- `/delete-account/`: how to delete your account, or only some of your data (`#some-data`)

The Privacy Policy and Terms are generated from the app's own text, so the two always match:

    python3 tools/make_site.py ../infotain-me .

(The first argument is a checkout of the app repository.)
