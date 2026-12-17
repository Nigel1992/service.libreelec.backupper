#!/bin/sh
# Vercel ignoreCommand: exit 0 = skip build, exit 1 = build.
[ "$VERCEL_GIT_COMMIT_REF" = "main" ] || exit 0

A=$(git show -s --format=%ae "$VERCEL_GIT_COMMIT_SHA" 2>/dev/null)
[ "$VERCEL_GIT_COMMIT_AUTHOR_LOGIN" = "Nigel1992" ] || [ "$A" = "thedjskywalker@gmail.com" ] || exit 0

B="${VERCEL_GIT_PREVIOUS_SHA:-}"
[ -n "$B" ] || B=$(git rev-parse "${VERCEL_GIT_COMMIT_SHA}^" 2>/dev/null) || exit 1

# If base commit isn't available in a shallow clone, proceed with build.
git cat-file -e "$B^{commit}" 2>/dev/null || exit 1

# Build only when files in this project changed; otherwise skip.
git diff --quiet "$B" "$VERCEL_GIT_COMMIT_SHA" -- . && exit 0
exit 1
