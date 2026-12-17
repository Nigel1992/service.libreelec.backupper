#!/bin/sh
[ "$VERCEL_GIT_COMMIT_REF" = "main" ] || exit 0
A=$(git show -s --format=%ae "$VERCEL_GIT_COMMIT_SHA" 2>/dev/null)
[ "$VERCEL_GIT_COMMIT_AUTHOR_LOGIN" = "Nigel1992" ] || [ "$A" = "thedjskywalker@gmail.com" ] || exit 0
B="${VERCEL_GIT_PREVIOUS_SHA:-$VERCEL_GIT_COMMIT_SHA^}"
git diff --quiet "$B" "$VERCEL_GIT_COMMIT_SHA" -- .
