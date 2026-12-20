// [argus] The fork's sidebar entries on upstream's nav registry (#8315):
// patches #65/#116 (Chronos or Scheduled tasks), #95 (Capability Center),
// #167 (Apps palette) and the Agora, Handbook and Feature Requests links.
import { afterEach, beforeEach, describe, expect, it, rs } from "@rstest/core";
import { cleanup, fireEvent, render, screen } from "@testing-library/react";
import type { ReactNode } from "react";

const gate = rs.hoisted(() => ({
  externalScheduler: false,
  capabilityCenterEnabled: true,
}));

rs.mock("next/dynamic", () => ({
  __esModule: true,
  default: () => () => null,
}));
rs.mock("next/navigation", () => ({
  usePathname: () => "/workspace/chats",
}));
rs.mock("next/link", () => ({
  default: ({
    href,
    children,
    ...rest
  }: {
    href: string;
    children: ReactNode;
  } & Record<string, unknown>) => (
    <a href={href} {...rest}>
      {children}
    </a>
  ),
}));
rs.mock("@/hooks/use-mobile", () => ({ useIsMobile: () => false }));
rs.mock("@/core/i18n/hooks", () => ({ useI18n: () => ({ t: enUS }) }));
rs.mock("@/components/workspace/nav-gate", () => ({
  useNavGateContext: () => ({
    user: null,
    staticMode: false,
    agentsEnabled: false,
    externalScheduler: gate.externalScheduler,
    capabilityCenterEnabled: gate.capabilityCenterEnabled,
    argusEntries: true,
  }),
}));
rs.mock("@/core/settings/hooks", () => ({
  useNavLayout: () => ({ version: 1, primary: [], more: [] }),
}));

import { SidebarProvider } from "@/components/ui/sidebar";
import {
  setCommandPaletteOpen,
  useCommandPaletteOpen,
} from "@/components/workspace/command-palette-store";
import { WorkspaceNavChatList } from "@/components/workspace/workspace-nav-chat-list";
import { enUS } from "@/core/i18n/locales/en-US";

function renderNav() {
  return render(
    <SidebarProvider>
      <WorkspaceNavChatList />
    </SidebarProvider>,
  );
}

beforeEach(() => {
  gate.externalScheduler = false;
  gate.capabilityCenterEnabled = true;
});

afterEach(() => {
  cleanup();
  setCommandPaletteOpen(false);
});

describe("WorkspaceNavChatList, Argus entries (DOM)", () => {
  it("links to the Agora knowledge page in a new tab, after Chronos", () => {
    renderNav();
    const agora = screen.getByRole("link", { name: /Agora/ });
    expect(agora.getAttribute("href")).toBe(
      "https://agora.acro.surfly.com/knowledge",
    );
    expect(agora.getAttribute("target")).toBe("_blank");
    expect(agora.getAttribute("rel")).toContain("noopener");

    const labels = screen
      .getAllByRole("link")
      .map((link) => link.textContent?.trim() ?? "");
    expect(labels.indexOf("Agora")).toBeGreaterThan(labels.indexOf("Chronos"));
    expect(screen.queryByRole("link", { name: /Scheduled tasks/ })).toBeNull();
  });

  it("shows the Capability Center when the feature flag is on", () => {
    renderNav();
    expect(
      screen.getByRole("link", { name: enUS.capabilities.title }),
    ).toBeTruthy();
  });

  it("hides the Capability Center when the feature flag is off", () => {
    gate.capabilityCenterEnabled = false;
    renderNav();
    expect(
      screen.queryByRole("link", { name: enUS.capabilities.title }),
    ).toBeNull();
  });

  it("links the Scheduled tasks page instead of Chronos with an external scheduler (argus patch #116)", () => {
    gate.externalScheduler = true;
    renderNav();
    const page = screen.getByRole("link", { name: /Scheduled tasks/ });
    expect(page.getAttribute("href")).toBe("/workspace/scheduled-tasks");
    expect(screen.queryByRole("link", { name: /Chronos/ })).toBeNull();
  });

  it("opens the command palette from the Apps entry and shows its shortcut (argus patch #167)", () => {
    let paletteOpen = false;
    function PaletteProbe() {
      paletteOpen = useCommandPaletteOpen();
      return null;
    }
    render(<PaletteProbe />);
    renderNav();
    const apps = screen.getByRole("button", { name: /Apps/ });
    expect(apps.textContent).toContain("K");
    expect(paletteOpen).toBe(false);
    fireEvent.click(apps);
    expect(paletteOpen).toBe(true);
  });
});
