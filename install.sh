#!/bin/bash
# Install GWS Claude Code skill and slash commands

set -e

CLAUDE_DIR="$HOME/.claude"
SKILLS_DIR="$CLAUDE_DIR/skills"
COMMANDS_DIR="$CLAUDE_DIR/commands"

echo "Creating directories..."
mkdir -p "$SKILLS_DIR/gws"
mkdir -p "$COMMANDS_DIR"

echo "Installing GWS skill..."
cp skills/gws/SKILL.md "$SKILLS_DIR/gws/SKILL.md"

echo "Installing slash commands..."
cp commands/morning-briefing.md "$COMMANDS_DIR/"
cp commands/meeting-prep.md "$COMMANDS_DIR/"
cp commands/meeting-followup.md "$COMMANDS_DIR/"
cp commands/inbox-zero.md "$COMMANDS_DIR/"
cp commands/create-slides.md "$COMMANDS_DIR/"

echo ""
echo "Done. Resources installed to:"
echo "  Skill:    $SKILLS_DIR/gws/SKILL.md"
echo "  Commands: $COMMANDS_DIR/{morning-briefing,meeting-prep,meeting-followup,inbox-zero,create-slides}.md"
echo ""
echo "Available slash commands in Claude Code:"
echo "  /morning-briefing"
echo "  /meeting-prep"
echo "  /meeting-followup"
echo "  /inbox-zero"
echo "  /create-slides"
echo ""
echo "Note: Add GWS read permissions to ~/.claude/settings.json — see README.md"
