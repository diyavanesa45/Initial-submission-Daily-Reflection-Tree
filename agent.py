#!/usr/bin/env python3
"""
Daily Reflection Tree — Deterministic CLI Agent
Loads the tree from reflection-tree.json and walks the user through it.
No LLM calls at runtime. Pure tree traversal with state management.
"""

import json
import os
import sys
import time
from datetime import datetime
from pathlib import Path

# ─── ANSI Colors ──────────────────────────────────────────────────────────────
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    CYAN    = "\033[96m"
    YELLOW  = "\033[93m"
    GREEN   = "\033[92m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"
    WHITE   = "\033[97m"
    GREY    = "\033[90m"

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def slow_print(text, delay=0.018, color=""):
    """Print text character by character for a thoughtful feel."""
    print(color, end="", flush=True)
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print(C.RESET)

def print_divider():
    print(f"\n{C.DIM}{'─' * 60}{C.RESET}\n")

def print_header():
    print(f"\n{C.CYAN}{C.BOLD}")
    print("  ╔══════════════════════════════════════════════╗")
    print("  ║       🌿  Daily Reflection Tree              ║")
    print("  ║       End-of-day · Honest · Deterministic    ║")
    print("  ╚══════════════════════════════════════════════╝")
    print(C.RESET)
    print(f"  {C.DIM}{datetime.now().strftime('%A, %B %d · %I:%M %p')}{C.RESET}\n")


# ─── State Manager ────────────────────────────────────────────────────────────
class State:
    def __init__(self):
        self.answers = {}        # node_id → selected answer text
        self.signals = {         # axis tallies
            "axis1": {"internal": 0, "external": 0},
            "axis2": {"contribution": 0, "entitlement": 0},
            "axis3": {"altrocentric": 0, "self": 0, "dyad": 0},
        }

    def record_answer(self, node_id: str, answer: str):
        self.answers[node_id] = answer

    def record_signal(self, signal: str):
        if not signal:
            return
        parts = signal.split(":")
        if len(parts) != 2:
            return
        axis, pole = parts[0], parts[1]
        if axis in self.signals and pole in self.signals[axis]:
            self.signals[axis][pole] += 1

    def dominant(self, axis: str) -> str:
        counts = self.signals.get(axis, {})
        if not counts:
            return "unclear"
        return max(counts, key=counts.get)

    def interpolate(self, text: str) -> str:
        """Replace {NODE_ID.answer} placeholders with recorded answers."""
        import re
        def replacer(match):
            ref = match.group(1)
            parts = ref.split(".")
            if len(parts) == 2:
                node_id, field = parts
                if field == "answer" and node_id in self.answers:
                    return self.answers[node_id]
            if ref == "axis1.dominant":
                return self.dominant("axis1")
            if ref == "axis2.dominant":
                return self.dominant("axis2")
            if ref == "axis3.dominant":
                return self.dominant("axis3")
            return match.group(0)
        return re.sub(r'\{([^}]+)\}', replacer, text)


# ─── Tree Engine ──────────────────────────────────────────────────────────────
class TreeEngine:
    def __init__(self, tree_path: str):
        with open(tree_path) as f:
            data = json.load(f)
        self.nodes = {n["id"]: n for n in data["nodes"]}
        self.state = State()
        self.session_log = []

    def get_node(self, node_id: str) -> dict:
        node = self.nodes.get(node_id)
        if not node:
            raise ValueError(f"Node '{node_id}' not found in tree.")
        return node

    def resolve_decision(self, node: dict) -> str:
        """Parse routing rules and return next node ID based on state."""
        rules = node.get("options", [])
        for rule in rules:
            # Handle signal-based routing: "signal=axis1:internal:TARGET"
            if rule.startswith("signal="):
                parts = rule[len("signal="):].split(":")
                if len(parts) == 3:
                    axis, pole, target = parts
                    dominant = self.state.dominant(axis)
                    if dominant == pole:
                        return target
            # Handle answer-based routing: "answer=Opt1|Opt2:TARGET"
            elif rule.startswith("answer="):
                content = rule[len("answer="):]
                answers_part, target = content.rsplit(":", 1)
                valid_answers = answers_part.split("|")
                # Check last recorded answer
                last_answer = list(self.state.answers.values())[-1] if self.state.answers else ""
                if last_answer in valid_answers:
                    return target
        # Fallback: return target field if set
        return node.get("target")

    def run(self):
        clear()
        print_header()
        current_id = "START"

        while current_id:
            node = self.get_node(current_id)
            node_type = node["type"]
            next_id = None

            if node_type == "start":
                next_id = self._handle_start(node)

            elif node_type == "question":
                next_id = self._handle_question(node)

            elif node_type == "decision":
                next_id = self._handle_decision(node)

            elif node_type == "reflection":
                next_id = self._handle_reflection(node)

            elif node_type == "bridge":
                next_id = self._handle_bridge(node)

            elif node_type == "summary":
                next_id = self._handle_summary(node)

            elif node_type == "end":
                self._handle_end(node)
                break

            current_id = next_id

    # ── Node Handlers ─────────────────────────────────────────────────────────

    def _handle_start(self, node: dict) -> str:
        text = self.state.interpolate(node["text"])
        slow_print(f"\n  {text}", color=C.WHITE)
        time.sleep(0.8)
        self._log("START", node["id"], None)
        return node.get("target")

    def _handle_question(self, node: dict) -> str:
        print_divider()
        text = self.state.interpolate(node["text"])
        slow_print(f"  {C.BOLD}{text}{C.RESET}", delay=0.012, color="")
        print()

        options = node["options"]
        for i, opt in enumerate(options, 1):
            print(f"  {C.CYAN}{i}.{C.RESET} {opt}")

        print()
        choice = self._get_choice(len(options))
        selected = options[choice - 1]

        self.state.record_answer(node["id"], selected)
        if node.get("signal"):
            self.state.record_signal(node["signal"])

        self._log("QUESTION", node["id"], selected)

        # Find next node: either explicit target or first child in tree
        if node.get("target"):
            return node["target"]
        return self._find_child(node["id"])

    def _handle_decision(self, node: dict) -> str:
        next_id = self.resolve_decision(node)
        self._log("DECISION", node["id"], f"→ {next_id}")
        return next_id

    def _handle_reflection(self, node: dict) -> str:
        print_divider()
        text = self.state.interpolate(node["text"])
        print(f"  {C.YELLOW}💡  Reflection{C.RESET}\n")
        slow_print(f"  {text}", delay=0.015, color=C.WHITE)
        print()

        if node.get("signal"):
            self.state.record_signal(node["signal"])

        input(f"  {C.DIM}[ Press Enter to continue ]{C.RESET}")
        self._log("REFLECTION", node["id"], None)

        if node.get("target"):
            return node["target"]
        return self._find_child(node["id"])

    def _handle_bridge(self, node: dict) -> str:
        print_divider()
        text = self.state.interpolate(node["text"])
        slow_print(f"\n  {C.MAGENTA}—  {text}{C.RESET}", delay=0.02, color="")
        time.sleep(0.6)
        self._log("BRIDGE", node["id"], None)
        return node.get("target") or self._find_child(node["id"])

    def _handle_summary(self, node: dict) -> str:
        print_divider()
        print(f"  {C.GREEN}{C.BOLD}📋  Your Reflection Summary{C.RESET}\n")
        time.sleep(0.4)

        # Build dynamic axis summaries
        templates = node.get("summaryTemplates", {})
        axis_summaries = {}
        for axis_key, poles in templates.items():
            dom = self.state.dominant(axis_key)
            axis_summaries[f"{axis_key}.summary"] = poles.get(dom, "")

        # Compose summary text
        text = self.state.interpolate(node["text"])
        # Replace summary templates
        for key, val in axis_summaries.items():
            text = text.replace("{" + key + "}", val)

        for line in text.split("\n"):
            slow_print(f"  {line}", delay=0.010, color=C.WHITE)
            time.sleep(0.05)

        print()
        input(f"  {C.DIM}[ Press Enter to close ]{C.RESET}")
        self._log("SUMMARY", node["id"], None)
        return node.get("target")

    def _handle_end(self, node: dict):
        print_divider()
        text = self.state.interpolate(node["text"])
        slow_print(f"\n  {C.CYAN}{C.BOLD}{text}{C.RESET}", delay=0.02, color="")
        time.sleep(0.5)
        print(f"\n  {C.DIM}Session complete. {datetime.now().strftime('%I:%M %p')}{C.RESET}\n")
        self._log("END", node["id"], None)
        self._save_session()

    # ── Utilities ─────────────────────────────────────────────────────────────

    def _find_child(self, parent_id: str) -> str | None:
        """Find the first node whose parentId matches this node's id."""
        for node in self.nodes.values():
            if node.get("parentId") == parent_id:
                return node["id"]
        return None

    def _get_choice(self, max_choice: int) -> int:
        while True:
            try:
                raw = input(f"  {C.CYAN}Your choice (1–{max_choice}):{C.RESET} ").strip()
                val = int(raw)
                if 1 <= val <= max_choice:
                    return val
                print(f"  {C.GREY}Please enter a number between 1 and {max_choice}.{C.RESET}")
            except (ValueError, KeyboardInterrupt):
                print(f"  {C.GREY}Please enter a number.{C.RESET}")

    def _log(self, node_type: str, node_id: str, value):
        self.session_log.append({
            "type": node_type,
            "id": node_id,
            "value": value,
            "timestamp": datetime.now().isoformat()
        })

    def _save_session(self):
        """Save the session log to a JSON file for audit."""
        logs_dir = Path("sessions")
        logs_dir.mkdir(exist_ok=True)
        filename = logs_dir / f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, "w") as f:
            json.dump({
                "date": datetime.now().isoformat(),
                "answers": self.state.answers,
                "signals": self.state.signals,
                "log": self.session_log
            }, f, indent=2)
        print(f"  {C.GREY}Session saved to {filename}{C.RESET}\n")


# ─── Entry Point ──────────────────────────────────────────────────────────────
def main():
    # Resolve tree path relative to this script
    script_dir = Path(__file__).parent
    tree_path = script_dir.parent / "tree" / "reflection-tree.json"

    if not tree_path.exists():
        # Try current directory
        tree_path = Path("tree/reflection-tree.json")

    if not tree_path.exists():
        print(f"Error: Could not find reflection-tree.json")
        print(f"Expected at: {tree_path}")
        sys.exit(1)

    engine = TreeEngine(str(tree_path))
    try:
        engine.run()
    except KeyboardInterrupt:
        print(f"\n\n  {C.DIM}Session interrupted. See you tomorrow.{C.RESET}\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
