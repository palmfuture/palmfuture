// Regenerate the profile's GitHub stats cards with the real github-readme-stats
// renderer (local clone), committed as SVG so the README never depends on a
// rate-limited public instance.
import fs from "node:fs";
import { fetchStats } from "/Users/palmfuture/workspaces/github-readme-stats/src/fetchers/stats.js";
import { renderStatsCard } from "/Users/palmfuture/workspaces/github-readme-stats/src/cards/stats.js";
import { fetchTopLanguages } from "/Users/palmfuture/workspaces/github-readme-stats/src/fetchers/top-languages.js";
import { renderTopLanguages } from "/Users/palmfuture/workspaces/github-readme-stats/src/cards/top-languages.js";

const OUT = "/Users/palmfuture/workspaces/palmfuture/assets";
const username = "palmfuture";

const stats = await fetchStats(username, false, [], false, false, false, undefined);
const statsSvg = renderStatsCard(stats, {
  show_icons: true,
  hide_border: true,
  include_all_commits: false,
});
fs.writeFileSync(`${OUT}/stats.svg`, statsSvg);

const langs = await fetchTopLanguages(username, [], 1, 1);
const langsSvg = renderTopLanguages(langs, {
  hide_border: true,
  layout: "compact",
  langs_count: 5,
});
fs.writeFileSync(`${OUT}/langs.svg`, langsSvg);

console.log("wrote stats.svg and langs.svg");