#!/usr/bin/env bash
set -e

read -rp "Enter your roll number (e.g. 25B1234): " ROLL

if [[ ! $ROLL =~ ^25B[0-9]{4}$ ]]; then
    echo "Invalid roll number. Use 25B followed by 4 digits." >&2
    exit 1
fi

for dir in theory_questions coding_questions; do
    if [[ ! -d $dir ]]; then
        echo "Folder '$dir' not found. Run this from the folder that contains it." >&2
        exit 1
    fi
done

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT

THEORY="$TMP/${ROLL}_theory_questions.zip"
CODING="$TMP/${ROLL}_coding_questions.zip"

zip -r "$THEORY" theory_questions
zip -r "$CODING" coding_questions

rm -f "$ROLL.zip"
zip -j "$ROLL.zip" "$THEORY" "$CODING"

echo "Submission file $ROLL.zip is generated, please submit it."