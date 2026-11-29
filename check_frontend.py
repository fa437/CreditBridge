
from pathlib import Path
from html.parser import HTMLParser
from collections import defaultdict

ROOT = Path(__file__).resolve().parent

# Files already identified during our frontend review.
# "provisional" means the original filename still needs confirmation.
EXPECTED = {
    "templates": [
        "app/templates/index.html",
        "app/templates/how-it-works.html",
        "app/templates/dashboard.html",
        "app/templates/base.html",
        "app/templates/auth/login.html",
        "app/templates/student/application-details.html",
        "app/templates/student/apply.html",
        "app/templates/student/document-catalogue.html",
        "app/templates/student/document-course.html",
        "app/templates/student/document-other.html",
        "app/templates/student/documents.html",
        "app/templates/student/performance.html",
        "app/templates/student/program.html",
        "app/templates/student/review.html",
        "app/templates/student/signature.html",
        "app/templates/student/student-dashboard.html",
        "app/templates/student/submitted.html",
        "app/templates/student/target-module.html",
    ],
    "css": [
        "app/static/css/styles.css",
        "app/static/css/language.css",
        "app/static/css/module-suggestions.css",
        "app/static/css/document-preview.css",
        "app/static/css/dashboard-help.css",
        "app/static/css/university-search.css",
    ],
    "js": [
        "app/static/js/document-steps.js",
        "app/static/js/document-upload-validation.js",
        "app/static/js/language.js",
        "app/static/js/module-credits-data.js",
        "app/static/js/safety-ux.js",
        "app/static/js/dashboard-help.js",
        "app/static/js/university-search.js",
    ],
}

# Dependencies referenced by the supplied HTML/JS but not yet
# confirmed as received. The checker reports these separately.
PENDING = [
    "app/static/css/workflow.css",
    "app/static/css/frontend-completion.css",
    "app/static/css/final-polish.css",
    "app/static/css/safety-ux.css",
    "app/static/css/submitted-documents.css",
    "app/static/css/dashboard-help.css",
    "app/static/js/app.js",
    "app/static/js/ui-enhancements.js",
    "app/static/js/attachment-store.js",
    "app/static/js/workflow.js",
    "app/static/js/frontend-completion.js",
    "app/static/js/final-polish.js",
    "app/static/js/dashboard-help.js",
]

# These names were suggested from the frontend links, but
# the original filenames have not yet been confirmed.
PROVISIONAL = [
    "app/templates/student/module.html",
    "app/static/js/module-suggestions.js",
]


class AssetParser(HTMLParser):
    """Collect local CSS and JavaScript references from HTML."""

    def __init__(self):
        super().__init__()
        self.references = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)

        if tag == "script" and attrs.get("src"):
            self.references.append(("js", attrs["src"]))

        if tag == "link" and attrs.get("href"):
            rel = attrs.get("rel", "").lower()
            href = attrs["href"]

            if "stylesheet" in rel:
                self.references.append(("css", href))


def exists(path):
    return (ROOT / path).is_file()


def print_group(title, paths):
    print(f"\n{title}")

    if not paths:
        print("  None")
        return

    for path in paths:
        print(f"  {'OK' if exists(path) else 'MISSING'}  {path}")


def main():
    print("=" * 65)
    print("CREDITBRIDGE FRONTEND CHECK")
    print("=" * 65)
    print(f"Project: {ROOT}")

    missing = []
    present = []

    for category, paths in EXPECTED.items():
        for path in paths:
            (present if exists(path) else missing).append(path)

    print_group("EXPECTED FILES", [
        path for paths in EXPECTED.values() for path in paths
    ])

    print_group("PENDING DEPENDENCIES", PENDING)
    print_group("PROVISIONAL FILENAMES", PROVISIONAL)

    # Check CSS and JS references inside all HTML templates.
    print("\nHTML ASSET REFERENCE CHECK")
    unresolved = set()
    reference_count = 0

    templates_dir = ROOT / "app/templates"

    if templates_dir.exists():
        for html_file in sorted(templates_dir.rglob("*.html")):
            parser = AssetParser()

            try:
                parser.feed(html_file.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError) as error:
                print(f"  Could not read {html_file}: {error}")
                continue

            for asset_type, reference in parser.references:
                reference = reference.strip()

                # Ignore external URLs, inline data and template expressions.
                if (
                    not reference
                    or reference.startswith(("http://", "https://", "//",
                                             "data:", "#"))
                    or "{{" in reference
                ):
                    continue

                filename = reference.split("?")[0].split("#")[0]
                basename = Path(filename).name

                if not basename:
                    continue

                folder = "css" if asset_type == "css" else "js"
                candidate = f"app/static/{folder}/{basename}"
                reference_count += 1

                if not exists(candidate):
                    unresolved.add((str(html_file.relative_to(ROOT)),
                                    reference, candidate))

    print(f"  Local CSS/JS references checked: {reference_count}")

    if unresolved:
        print("\nUNRESOLVED ASSET REFERENCES")
        for html_file, reference, expected_path in sorted(unresolved):
            print(f"  HTML: {html_file}")
            print(f"  Ref:  {reference}")
            print(f"  Expected file: {expected_path}")
    else:
        print("  All detected local CSS/JS references were found.")

    # Show frontend files that exist but are not in our inventory.
    known = {
        Path(path).resolve()
        for paths in EXPECTED.values()
        for path in paths
    }
    known.update((ROOT / path).resolve() for path in PENDING)
    known.update((ROOT / path).resolve() for path in PROVISIONAL)

    actual_frontend = []
    for folder in ("app/templates", "app/static/css", "app/static/js"):
        directory = ROOT / folder
        if directory.exists():
            actual_frontend.extend(
                file for file in directory.rglob("*") if file.is_file()
            )

    extras = [
        str(file.relative_to(ROOT))
        for file in actual_frontend
        if file.resolve() not in known
    ]

    print("\nUNLISTED FRONTEND FILES")
    if extras:
        for path in sorted(extras):
            print(f"  EXTRA  {path}")
    else:
        print("  None")

    print("\n" + "=" * 65)
    print("SUMMARY")
    print("=" * 65)
    print(f"Expected files found: {len(present)}")
    print(f"Expected files missing: {len(missing)}")
    print(f"Pending dependencies: {sum(exists(p) for p in PENDING)}/{len(PENDING)}")
    print(f"Unresolved HTML references: {len(unresolved)}")
    print(f"Unlisted frontend files: {len(extras)}")

    if missing:
        print("\nMissing expected files:")
        for path in missing:
            print(f"  - {path}")

    print("\nCheck completed. No files were modified.")


if __name__ == "__main__":
    main()
