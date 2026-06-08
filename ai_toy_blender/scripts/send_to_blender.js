const net = require("net");
const fs = require("fs");

const code = process.argv[2] ? fs.readFileSync(process.argv[2], "utf8") : `
import sys
sys.path.append(r"C:\\Users\\lenovo\\Desktop\\ai_toy_blender\\scripts")

from character import create_mochi
from materials import apply_all_materials

body = create_mochi(expression="happy", pose="sit")
eyes = (bpy.data.objects.get("Mochi_Eye_L"), bpy.data.objects.get("Mochi_Eye_R"))
blush_objs = [bpy.data.objects.get("Mochi_Blush_L"), bpy.data.objects.get("Mochi_Blush_R")]
apply_all_materials(body, eyes, blush_objs)
print("Mochi created!")
`;

const client = new net.Socket();
const cmd = JSON.stringify({
  type: "execute_code",
  params: { code: code.trim() }
});

client.connect(9876, "127.0.0.1", () => {
  client.write(cmd);
});

let buffer = "";
client.on("data", (data) => {
  buffer += data.toString();
});
client.on("close", () => {
  try {
    console.log(JSON.stringify(JSON.parse(buffer), null, 2));
  } catch {
    console.log(buffer);
  }
  process.exit(0);
});
client.on("error", (err) => {
  console.error("Error:", err.message);
  process.exit(1);
});

setTimeout(() => process.exit(1), 30000);
