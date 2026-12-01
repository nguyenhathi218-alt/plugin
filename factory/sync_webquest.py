import json
import os
from pathlib import Path

c = json.loads((Path(__file__).parent / "catalog.json").read_text(encoding="utf-8"))
entries = []
for p in c["plugins"]:
    entries.append({
        "slug": p["slug"],
        "name": p["displayName"],
        "shortDescription": p["shortDescription"],
        "longDescription": p["longDescription"],
        "category": p["category"],
        "developerName": p["developerName"],
        "partnerName": p["partnerName"],
        "partnerUrl": p["affiliateUrl"],
        "capabilities": p["capabilities"],
        "examplePrompts": p["defaultPrompt"],
        "faqs": [
            {
                "q": "Does this plugin store or share my submitted text?",
                "a": "No. This plugin runs as a stateless prompt skill inside your AI assistant and does not store user conversations on external WebQuest servers.",
            },
            {
                "q": "How are partner recommendations disclosed?",
                "a": f"Any affiliate recommendation to independent tools such as {p['partnerName']} is clearly labeled with an affiliate disclosure notice.",
            },
        ],
    })

ts = (
    "export interface AiPluginEntry {\n"
    "  slug: string;\n"
    "  name: string;\n"
    "  shortDescription: string;\n"
    "  longDescription: string;\n"
    "  category: string;\n"
    "  developerName: string;\n"
    "  partnerName: string;\n"
    "  partnerUrl: string;\n"
    "  capabilities: string[];\n"
    "  examplePrompts: string[];\n"
    "  faqs: { q: string; a: string }[];\n"
    "}\n\n"
    "export const WEBQUEST_PLUGINS: AiPluginEntry[] = "
    + json.dumps(entries, indent=2, ensure_ascii=False)
    + ";\n\n"
    "export function getWebQuestPlugin(slug: string): AiPluginEntry | undefined {\n"
    "  return WEBQUEST_PLUGINS.find((p) => p.slug === slug);\n"
    "}\n"
)

webquest_dir = Path(os.environ.get("WEBQUEST_DIR", str(Path.home() / "coding" / "webquest")))
out_path = webquest_dir / "src" / "lib" / "ai-plugins.ts"
out_path.write_text(ts, encoding="utf-8")
print(f"Synced {len(entries)} plugins to {out_path}")
