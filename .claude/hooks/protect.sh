#!/bin/bash
INPUT=$(cat)
FILE=$(echo "$INPUT" | jq -r '.tool_input.file_path // empty')

if [[ -z "$FILE" ]]; then
  exit 0
fi

# .env, secrets, credentials dosyalarini koru
if [[ "$FILE" == *".env"* ]] || [[ "$FILE" == *"secret"* ]] || [[ "$FILE" == *"credential"* ]]; then
  echo "ENGELLENDI: $FILE korumali bir dosyadir!" >&2
  exit 2
fi

exit 0
