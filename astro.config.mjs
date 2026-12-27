import { defineConfig } from "astro/config";

// Static output, no adapter — deployed to Cloudflare Workers as static assets.
// build.format "file" pairs with html_handling "auto-trailing-slash" in wrangler.jsonc.
export default defineConfig({
  output: "static",
  build: {
    format: "file",
  },
});
