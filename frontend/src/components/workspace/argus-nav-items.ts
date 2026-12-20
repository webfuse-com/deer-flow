import {
  BookOpenTextIcon,
  Clock3Icon,
  LandmarkIcon,
  LayoutGridIcon,
  LightbulbIcon,
} from "lucide-react";

import { setCommandPaletteOpen } from "./command-palette-store";
import type { NavItemDefinition } from "./nav-registry";

/**
 * [argus] Sidebar entries the fork adds to upstream's registry (#8315).
 * `resolveNavLayout` inserts an entry missing from a saved layout by its
 * `order`, so these land next to upstream's entries in a customized menu too.
 */
export const ARGUS_NAV_ITEMS: readonly NavItemDefinition[] = [
  {
    // [argus patch #167] Opens the command palette (apps, projects and
    // company tools) and shows its shortcut so people learn it.
    key: "apps",
    configurable: true,
    defaultGroup: "primary",
    order: 25,
    label: (t) => t.sidebar.apps,
    icon: LayoutGridIcon,
    target: { kind: "action", run: () => setCommandPaletteOpen(true) },
    isEnabled: (ctx) => ctx.argusEntries === true,
  },
  {
    // [argus patch #65/#116] Without an external scheduler behind the
    // Scheduled tasks page, schedules live in Chronos.
    key: "chronos",
    configurable: true,
    defaultGroup: "primary",
    order: 31,
    label: () => "Chronos",
    icon: Clock3Icon,
    target: { kind: "external", href: "https://chronos.acro.surfly.com/jobs" },
    isEnabled: (ctx) =>
      ctx.argusEntries === true && ctx.externalScheduler === false,
  },
  {
    key: "agora",
    configurable: true,
    defaultGroup: "primary",
    order: 41,
    label: () => "Agora",
    icon: LandmarkIcon,
    target: {
      kind: "external",
      href: "https://agora.acro.surfly.com/knowledge",
    },
    isEnabled: (ctx) => ctx.argusEntries === true,
  },
  {
    key: "handbook",
    configurable: true,
    defaultGroup: "primary",
    order: 42,
    label: () => "Handbook",
    icon: BookOpenTextIcon,
    target: {
      kind: "external",
      href: "https://apps-nicholas.acro.surfly.com/akropolis-handbook/",
    },
    isEnabled: (ctx) => ctx.argusEntries === true,
  },
  {
    key: "feature-requests",
    configurable: true,
    defaultGroup: "primary",
    order: 43,
    label: () => "Feature Requests",
    icon: LightbulbIcon,
    target: {
      kind: "external",
      href: "https://apps-nicholas.acro.surfly.com/acropolis-feature-requests/",
    },
    isEnabled: (ctx) => ctx.argusEntries === true,
  },
];
