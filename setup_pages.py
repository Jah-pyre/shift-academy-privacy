#!/usr/bin/env python3
"""Create the PUBLIC privacy-page repo and enable GitHub Pages for it.

Uses the same GitHub API auth as the github-push connector (api_push_project).
Usage:
  python3 setup_pages.py create   # create public repo if missing
  python3 setup_pages.py enable   # enable Pages (source: main, /)
  python3 setup_pages.py status   # show Pages status / html_url
"""
import sys

sys.path.insert(0, "/home/hatch/workspace/custom-connectors/custom.github-push/bin")
import api_push_project as p

REPO = "Jah-pyre/shift-academy-privacy"


def main():
    action = sys.argv[1] if len(sys.argv) > 1 else "status"
    if action == "create":
        try:
            r = p.api("GET", "/repos/" + REPO)
            print("repo already exists:", r["full_name"], "| private:", r["private"])
            if r["private"]:
                print("WARNING: repo is private; Pages on a free account needs it public.")
            return 0
        except Exception as e:
            if getattr(e, "code", None) != 404:
                raise
        r = p.api("POST", "/user/repos", {
            "name": "shift-academy-privacy",
            "private": False,
            "description": "Public Privacy Policy page for the Shift Academy app (offline NLP teaching app).",
        })
        print("created repo:", r["full_name"], "| private:", r["private"])
        return 0
    if action == "enable":
        try:
            r = p.api("POST", "/repos/" + REPO + "/pages",
                      {"source": {"branch": "main", "path": "/"}})
            print("pages enabled:", r.get("html_url"), "| status:", r.get("status"))
        except Exception as e:
            if getattr(e, "code", None) == 409:
                r = p.api("GET", "/repos/" + REPO + "/pages")
                print("pages already exists:", r.get("html_url"), "| status:", r.get("status"))
            else:
                raise
        return 0
    if action == "status":
        r = p.api("GET", "/repos/" + REPO + "/pages")
        print("html_url:", r.get("html_url"))
        print("status:", r.get("status"))
        print("source:", r.get("source"))
        return 0
    print("unknown action:", action)
    return 1


if __name__ == "__main__":
    sys.exit(main())
