"""HTML/CSS/JS template for the BrainMap Planner-style Note Application UI."""

UI_HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>BrainMap — Notes & Planner</title>
  <style>
    :root {
      --bg-outer: #dfe8f1;
      --bg-shell: #ecf2f7;
      --bg-sidebar: #e7eef5;
      --bg-rail: #ffffff;
      --bg-card: #ffffff;
      --bg-card-soft: rgba(255, 255, 255, 0.72);
      --border-soft: #d7e1ec;
      --border-subtle: #e3ebf3;
      --text-main: #0f172a;
      --text-muted: #64748b;
      --text-faint: #94a3b8;
      --accent-dark: #0f172a;
      --accent-pill: #dde5ef;
      --accent-blue: #3b82f6;
      --danger: #dc2626;
      --shadow-card: 0 10px 26px rgba(15, 23, 42, 0.06);
      --shadow-soft: 0 4px 12px rgba(15, 23, 42, 0.04);
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, sans-serif;
      background: linear-gradient(145deg, #d7e3ee 0%, #eaf0f6 55%, #dfe8f1 100%);
      color: var(--text-main);
      min-height: 100vh;
      padding: 16px;
      display: flex;
      justify-content: center;
      align-items: stretch;
    }

    .app-shell {
      width: 100%;
      max-width: 1440px;
      min-height: calc(100vh - 32px);
      background: var(--bg-shell);
      border-radius: 26px;
      border: 1px solid rgba(255, 255, 255, 0.85);
      box-shadow: 0 24px 60px rgba(15, 23, 42, 0.12);
      display: flex;
      overflow: hidden;
    }

    /* Left Icon Rail */
    .icon-rail {
      width: 66px;
      background: var(--bg-rail);
      border-right: 1px solid var(--border-subtle);
      padding: 18px 10px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 10px;
      flex-shrink: 0;
    }

    .rail-brand {
      width: 44px;
      height: 44px;
      border-radius: 14px;
      background: var(--accent-dark);
      color: #ffffff;
      display: flex;
      align-items: center;
      justify-content: center;
      margin-bottom: 10px;
      cursor: pointer;
      box-shadow: 0 6px 14px rgba(15, 23, 42, 0.22);
    }

    .rail-btn {
      width: 42px;
      height: 42px;
      border-radius: 12px;
      border: none;
      background: transparent;
      color: var(--text-muted);
      display: flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: all 0.16s ease;
      position: relative;
    }

    .rail-btn:hover {
      background: #f1f5f9;
      color: var(--text-main);
    }

    .rail-btn.active {
      background: #e9eff6;
      color: var(--text-main);
    }

    .rail-spacer {
      flex: 1;
    }

    /* Middle Planner Sidebar */
    .planner-pane {
      width: 300px;
      background: var(--bg-sidebar);
      border-right: 1px solid var(--border-subtle);
      padding: 20px 18px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      flex-shrink: 0;
    }

    .workspace-brand {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 13px;
      color: var(--text-muted);
      padding: 0 4px;
    }

    .workspace-brand strong {
      color: var(--text-main);
      font-weight: 700;
    }

    .status-dot {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 11px;
      background: rgba(255, 255, 255, 0.75);
      padding: 4px 9px;
      border-radius: 999px;
      border: 1px solid var(--border-soft);
      color: #0f766e;
      font-weight: 600;
    }

    .status-dot::before {
      content: "";
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: #10b981;
    }

    .section-heading {
      font-size: 18px;
      font-weight: 600;
      color: var(--text-main);
      padding: 2px 4px 4px;
    }

    .nav-list {
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .nav-item {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 10px 12px;
      border-radius: 13px;
      border: 1px solid transparent;
      background: transparent;
      color: #334155;
      font-size: 14px;
      font-weight: 500;
      cursor: pointer;
      transition: all 0.15s ease;
      text-align: left;
      width: 100%;
    }

    .nav-item:hover {
      background: rgba(255, 255, 255, 0.55);
    }

    .nav-item.active {
      background: #f8fafc;
      border-color: rgba(255, 255, 255, 0.9);
      box-shadow: var(--shadow-soft);
      color: var(--text-main);
      font-weight: 600;
    }

    .nav-label {
      flex: 1;
    }

    .count-pill {
      background: var(--accent-pill);
      color: #334155;
      font-size: 11px;
      font-weight: 700;
      padding: 2px 7px;
      border-radius: 7px;
      min-width: 22px;
      text-align: center;
    }

    /* Analog Clock Card */
    .widget-card {
      background: var(--bg-card);
      border-radius: 20px;
      padding: 16px;
      box-shadow: var(--shadow-card);
      border: 1px solid rgba(255, 255, 255, 0.9);
    }

    .clock-card {
      display: flex;
      align-items: center;
      gap: 16px;
    }

    .clock-info {
      display: flex;
      flex-direction: column;
      gap: 3px;
    }

    .clock-time {
      font-size: 21px;
      font-weight: 600;
      color: var(--text-main);
      letter-spacing: -0.02em;
    }

    .clock-date {
      font-size: 12.5px;
      color: var(--text-muted);
    }

    /* Calendar Card */
    .cal-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 10px;
      padding: 0 4px;
    }

    .cal-title {
      font-size: 14px;
      font-weight: 600;
      color: #334155;
    }

    .cal-nav {
      display: flex;
      gap: 6px;
    }

    .cal-nav button {
      width: 26px;
      height: 26px;
      border-radius: 8px;
      border: none;
      background: transparent;
      color: var(--text-muted);
      cursor: pointer;
      font-size: 14px;
    }

    .cal-nav button:hover {
      background: #eef2f7;
      color: var(--text-main);
    }

    .cal-grid {
      display: grid;
      grid-template-columns: repeat(7, 1fr);
      gap: 4px;
      text-align: center;
    }

    .cal-weekday {
      font-size: 11px;
      color: var(--text-faint);
      font-weight: 600;
      padding-bottom: 4px;
    }

    .cal-day {
      font-size: 12px;
      height: 28px;
      display: flex;
      align-items: center;
      justify-content: center;
      border-radius: 8px;
      color: #334155;
      cursor: pointer;
      border: none;
      background: transparent;
    }

    .cal-day:hover {
      background: #eef2f7;
    }

    .cal-day.muted {
      color: #cbd5e1;
    }

    .cal-day.today {
      background: var(--accent-dark);
      color: #ffffff;
      font-weight: 700;
    }

    .cal-day.selected:not(.today) {
      background: #dde5ef;
      font-weight: 600;
    }

    /* Filter Chips in Sidebar */
    .sidebar-chips {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      padding: 0 2px;
    }

    .chip {
      font-size: 11.5px;
      padding: 4px 10px;
      border-radius: 999px;
      border: 1px solid var(--border-soft);
      background: rgba(255, 255, 255, 0.72);
      color: #475569;
      cursor: pointer;
      transition: all 0.14s ease;
    }

    .chip:hover,
    .chip.active {
      background: var(--accent-dark);
      color: #ffffff;
      border-color: var(--accent-dark);
    }

    /* Main Workspace */
    .main-pane {
      flex: 1;
      padding: 22px 26px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      min-width: 0;
    }

    .topbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
    }

    .topbar-left {
      display: flex;
      flex-direction: column;
      gap: 4px;
    }

    .page-title {
      font-size: 20px;
      font-weight: 600;
      color: var(--text-main);
    }

    .view-sub {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      font-size: 13px;
      color: #475569;
      font-weight: 500;
    }

    .topbar-actions {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .search-box {
      display: flex;
      align-items: center;
      gap: 8px;
      background: rgba(255, 255, 255, 0.85);
      border: 1px solid var(--border-soft);
      border-radius: 12px;
      padding: 7px 12px;
      min-width: 220px;
    }

    .search-box input {
      border: none;
      background: transparent;
      outline: none;
      font-size: 13px;
      color: var(--text-main);
      width: 100%;
    }

    .btn {
      border: 1px solid var(--border-soft);
      background: rgba(255, 255, 255, 0.86);
      color: #334155;
      border-radius: 11px;
      padding: 7px 12px;
      font-size: 12.5px;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: all 0.14s ease;
    }

    .btn:hover {
      background: #ffffff;
      box-shadow: var(--shadow-soft);
    }

    .btn-primary {
      background: var(--accent-dark);
      color: #ffffff;
      border-color: var(--accent-dark);
    }

    .btn-primary:hover {
      background: #1e293b;
    }

    .btn-danger {
      color: var(--danger);
      border-color: #fecaca;
      background: #fef2f2;
    }

    .btn-danger:hover {
      background: #fee2e2;
    }

    /* Quick Add Bar (matches reference '+ Add todo, press ENTER to save') */
    .quick-add {
      background: rgba(255, 255, 255, 0.66);
      border: 1px solid var(--border-soft);
      border-radius: 15px;
      padding: 10px 14px;
      display: flex;
      align-items: center;
      gap: 10px;
      box-shadow: var(--shadow-soft);
    }

    .quick-add input {
      flex: 1;
      border: none;
      background: transparent;
      outline: none;
      font-size: 14px;
      color: var(--text-main);
      min-width: 120px;
    }

    .quick-add select {
      border: 1px solid var(--border-soft);
      background: #ffffff;
      color: #334155;
      border-radius: 9px;
      padding: 5px 8px;
      font-size: 12px;
      font-weight: 500;
      outline: none;
    }

    .keycap {
      font-size: 11px;
      font-weight: 600;
      color: #64748b;
      background: #e2e8f0;
      padding: 3px 7px;
      border-radius: 6px;
      white-space: nowrap;
    }

    /* Split List + Editor Workspace */
    .workspace-split {
      flex: 1;
      display: grid;
      grid-template-columns: 1.05fr 1fr;
      gap: 18px;
      min-height: 0;
      align-items: start;
    }

    @media (max-width: 1060px) {
      .workspace-split {
        grid-template-columns: 1fr;
      }
      .planner-pane {
        display: none;
      }
    }

    .notes-column {
      display: flex;
      flex-direction: column;
      gap: 12px;
      max-height: calc(100vh - 210px);
      overflow-y: auto;
      padding-right: 4px;
    }

    .group-header {
      display: flex;
      align-items: center;
      gap: 8px;
      background: transparent;
      border: none;
      color: #334155;
      font-size: 13.5px;
      font-weight: 600;
      cursor: pointer;
      padding: 4px 2px;
      width: 100%;
      text-align: left;
    }

    .group-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }

    .note-row {
      background: rgba(255, 255, 255, 0.88);
      border: 1px solid var(--border-subtle);
      border-radius: 13px;
      padding: 10px 12px;
      display: flex;
      align-items: center;
      gap: 10px;
      cursor: pointer;
      transition: all 0.14s ease;
    }

    .note-row:hover {
      background: #ffffff;
      box-shadow: var(--shadow-soft);
      transform: translateY(-1px);
    }

    .note-row.selected {
      background: #ffffff;
      border-color: var(--accent-dark);
      box-shadow: var(--shadow-card);
    }

    .grip {
      color: var(--text-faint);
      font-size: 14px;
      letter-spacing: -1px;
      user-select: none;
    }

    .folder-pill {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 4px 9px;
      border-radius: 8px;
      border: 1px solid var(--border-soft);
      background: #f8fafc;
      font-size: 11.5px;
      font-weight: 600;
      color: #334155;
      white-space: nowrap;
    }

    .folder-pill.pinned {
      background: #0f172a;
      color: #ffffff;
      border-color: #0f172a;
    }

    .note-row-body {
      flex: 1;
      min-width: 0;
      display: flex;
      flex-direction: column;
      gap: 2px;
    }

    .note-row-title {
      font-size: 13.5px;
      font-weight: 600;
      color: var(--text-main);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .note-row-preview {
      font-size: 12px;
      color: var(--text-muted);
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .row-actions {
      display: flex;
      align-items: center;
      gap: 4px;
    }

    .mini-btn {
      border: none;
      background: transparent;
      color: var(--text-muted);
      border-radius: 7px;
      padding: 4px 6px;
      font-size: 12px;
      cursor: pointer;
    }

    .mini-btn:hover {
      background: #eef2f7;
      color: var(--text-main);
    }

    .mini-btn.del:hover {
      background: #fee2e2;
      color: var(--danger);
    }

    /* Editor Card */
    .editor-card {
      background: #ffffff;
      border-radius: 20px;
      padding: 20px;
      box-shadow: var(--shadow-card);
      border: 1px solid rgba(255, 255, 255, 0.95);
      display: flex;
      flex-direction: column;
      gap: 12px;
      min-height: 460px;
    }

    .editor-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }

    .editor-title {
      font-size: 20px;
      font-weight: 700;
      color: var(--text-main);
      border: none;
      border-bottom: 1px solid var(--border-subtle);
      padding: 6px 2px;
      outline: none;
      width: 100%;
    }

    .editor-title:focus {
      border-bottom-color: var(--accent-dark);
    }

    .editor-meta {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      font-size: 12px;
      color: var(--text-muted);
    }

    .editor-meta select,
    .tag-input {
      border: 1px solid var(--border-soft);
      border-radius: 8px;
      padding: 4px 8px;
      font-size: 12px;
      color: var(--text-main);
      background: #f8fafc;
      outline: none;
    }

    .tags-bar {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 6px;
    }

    .tag-chip {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      font-size: 11.5px;
      font-weight: 600;
      background: #eef2f7;
      color: #334155;
      padding: 3px 9px;
      border-radius: 999px;
    }

    .tag-chip button {
      border: none;
      background: transparent;
      color: #64748b;
      cursor: pointer;
      font-weight: 700;
      font-size: 12px;
    }

    .editor-content {
      flex: 1;
      min-height: 230px;
      border: 1px solid var(--border-subtle);
      border-radius: 14px;
      padding: 12px 14px;
      font-family: inherit;
      font-size: 14px;
      line-height: 1.55;
      color: var(--text-main);
      resize: vertical;
      outline: none;
      background: #fafcff;
    }

    .editor-content:focus {
      border-color: #94a3b8;
      background: #ffffff;
    }

    .editor-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
      font-size: 12px;
      color: var(--text-muted);
    }

    .empty-box {
      background: rgba(255, 255, 255, 0.72);
      border: 1px dashed var(--border-soft);
      border-radius: 16px;
      padding: 28px 20px;
      text-align: center;
      color: var(--text-muted);
      font-size: 13.5px;
    }

    .toast {
      position: fixed;
      bottom: 20px;
      right: 24px;
      background: var(--accent-dark);
      color: #ffffff;
      padding: 9px 15px;
      border-radius: 10px;
      font-size: 12.5px;
      font-weight: 600;
      box-shadow: 0 10px 25px rgba(15, 23, 42, 0.2);
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.2s ease;
    }

    .toast.show {
      opacity: 1;
    }
  </style>
</head>
<body>
  <div class="app-shell">
    <!-- Slim Left Icon Rail -->
    <aside class="icon-rail" aria-label="Primary rail">
      <div class="rail-brand" title="BrainMap Notes" onclick="setView('all')">
        <svg width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24">
          <rect x="4" y="4" width="16" height="16" rx="3"></rect>
          <path d="M8 9h8M8 13h8M8 17h5"></path>
        </svg>
      </div>
      <button class="rail-btn" id="rail-pinned" title="Pinned Notes" onclick="setView('pinned')">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
          <path d="M18 8a6 6 0 0 0-12 0c0 7-3 9-3 9h18s-3-2-3-9"></path>
          <path d="M13.73 21a2 2 0 0 1-3.46 0"></path>
        </svg>
      </button>
      <button class="rail-btn" id="rail-work" title="Work Folder" onclick="setFolder('Work')">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
          <path d="M3 21h18M5 21V7l8-4v18M19 21V11l-6-4"></path>
        </svg>
      </button>
      <button class="rail-btn" id="rail-personal" title="Personal Folder" onclick="setFolder('Personal')">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
          <circle cx="12" cy="8" r="4"></circle>
          <path d="M4 20c0-4 4-6 8-6s8 2 8 6"></path>
        </svg>
      </button>
      <button class="rail-btn active" id="rail-all" title="All Notes" onclick="setView('all')">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
          <path d="M9 11l3 3L22 4"></path>
          <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"></path>
        </svg>
      </button>
      <button class="rail-btn" id="rail-archived" title="Archived Notes" onclick="setView('archived')">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
          <polyline points="14 2 14 8 20 8"></polyline>
        </svg>
      </button>
      <div class="rail-spacer"></div>
      <button class="rail-btn" title="Export Markdown" onclick="downloadExport('md')">
        <svg width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
          <ellipse cx="12" cy="5" rx="9" ry="3"></ellipse>
          <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"></path>
          <path d="M3 12c0 1.66 4 3 9 3s9-1.34 9-3"></path>
        </svg>
      </button>
    </aside>

    <!-- Planner / Overview Sidebar -->
    <aside class="planner-pane">
      <div class="workspace-brand">
        <span>Notes <strong>Main</strong></span>
        <span class="status-dot">SQLite Ready</span>
      </div>

      <div>
        <div class="section-heading">Planner</div>
        <div class="nav-list">
          <button class="nav-item active" id="nav-all" onclick="setView('all')">
            <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
              <rect x="3" y="4" width="18" height="16" rx="3"></rect>
              <path d="M8 10l4 4 4-4"></path>
            </svg>
            <span class="nav-label">All Notes</span>
            <span class="count-pill" id="count-all">0</span>
            <span>&rsaquo;</span>
          </button>
          <button class="nav-item" id="nav-pinned" onclick="setView('pinned')">
            <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
              <circle cx="12" cy="12" r="9"></circle>
              <path d="M9 12l2 2 4-4"></path>
            </svg>
            <span class="nav-label">Pinned</span>
            <span class="count-pill" id="count-pinned">0</span>
          </button>
          <button class="nav-item" id="nav-archived" onclick="setView('archived')">
            <svg width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" viewBox="0 0 24 24">
              <polygon points="12 2 2 7 12 12 22 7 12 2"></polygon>
              <polyline points="2 17 12 22 22 17"></polyline>
              <polyline points="2 12 12 17 22 12"></polyline>
            </svg>
            <span class="nav-label">Archived</span>
            <span class="count-pill" id="count-archived">0</span>
          </button>
        </div>
      </div>

      <!-- Analog Clock + Date Widget -->
      <div class="widget-card clock-card">
        <canvas id="analogClock" width="94" height="94" aria-label="Analog clock"></canvas>
        <div class="clock-info">
          <div class="clock-time" id="digitalTime">--:--</div>
          <div class="clock-date" id="digitalDate">---</div>
        </div>
      </div>

      <!-- Interactive Calendar Widget -->
      <div class="widget-card">
        <div class="cal-header">
          <span class="cal-title" id="calTitle">Month YYYY</span>
          <div class="cal-nav">
            <button type="button" onclick="shiftMonth(-1)" title="Previous month">&lsaquo;</button>
            <button type="button" onclick="shiftMonth(1)" title="Next month">&rsaquo;</button>
          </div>
        </div>
        <div class="cal-grid" id="calGrid"></div>
      </div>

      <!-- Tag Filter Chips -->
      <div>
        <div style="font-size:12px;font-weight:600;color:#64748b;margin:0 4px 6px;">Tags</div>
        <div class="sidebar-chips" id="tagChips"></div>
      </div>
    </aside>

    <!-- Main Right Workspace -->
    <main class="main-pane">
      <div class="topbar">
        <div class="topbar-left">
          <div class="page-title">BrainMap Notes</div>
          <div class="view-sub" id="viewSubtitle">All Active Notes</div>
        </div>

        <div class="topbar-actions">
          <div class="search-box">
            <svg width="14" height="14" fill="none" stroke="#64748b" stroke-width="2" viewBox="0 0 24 24">
              <circle cx="11" cy="11" r="8"></circle>
              <line x1="21" y1="21" x2="16.65" y2="16.65"></line>
            </svg>
            <input id="searchInput" type="search" placeholder="Search notes..." oninput="onSearchInput()" />
          </div>
          <button class="btn" onclick="seedDemoNotes()">+ Demo</button>
          <button class="btn" onclick="downloadExport('json')">Export JSON</button>
          <button class="btn" onclick="downloadExport('md')">Export MD</button>
        </div>
      </div>

      <!-- Quick Add Input Bar -->
      <div class="quick-add">
        <span style="font-size:18px;color:#475569;font-weight:600;">+</span>
        <input
          id="quickTitle"
          type="text"
          placeholder="Add note, press ENTER to save"
          onkeydown="if(event.key==='Enter'){quickCreateNote();}"
        />
        <select id="quickFolder" aria-label="Folder">
          <option value="Notes">Notes</option>
          <option value="Work">Work</option>
          <option value="Personal">Personal</option>
          <option value="Ideas">Ideas</option>
        </select>
        <span class="keycap">&crarr; ENTER</span>
        <button class="btn btn-primary" onclick="quickCreateNote()">Add Note</button>
      </div>

      <!-- Split View: Collapsible Note Groups + Note Editor -->
      <div class="workspace-split">
        <section class="notes-column" id="notesColumn"></section>

        <section class="editor-card" id="editorCard">
          <div class="empty-box" id="editorEmpty">
            Select a note on the left or type a title above and press <strong>ENTER</strong> to create one.
          </div>

          <div id="editorForm" style="display:none;flex-direction:column;gap:12px;height:100%;">
            <div class="editor-top">
              <span style="font-size:12px;color:#64748b;font-weight:600;" id="editorNoteId">Note #1</span>
              <div style="display:flex;gap:6px;flex-wrap:wrap;">
                <button class="btn" id="btnPin" onclick="toggleCurrentPin()">Pin</button>
                <button class="btn" id="btnArchive" onclick="toggleCurrentArchive()">Archive</button>
                <button class="btn btn-danger" onclick="deleteCurrentNote()">Delete</button>
              </div>
            </div>

            <input id="editTitle" class="editor-title" type="text" placeholder="Note title..." oninput="scheduleAutosave()" />

            <div class="editor-meta">
              <label>Folder:
                <select id="editFolder" onchange="saveCurrentNote()">
                  <option value="Notes">Notes</option>
                  <option value="Work">Work</option>
                  <option value="Personal">Personal</option>
                  <option value="Ideas">Ideas</option>
                </select>
              </label>
              <span id="wordCountBadge">0 words</span>
              <span id="updatedAtBadge"></span>
            </div>

            <div class="tags-bar" id="editorTags"></div>
            <div style="display:flex;gap:6px;align-items:center;">
              <input
                id="newTagInput"
                class="tag-input"
                type="text"
                placeholder="Add tag & press Enter..."
                onkeydown="if(event.key==='Enter'){addTagToCurrent();}"
              />
              <button class="btn" onclick="addTagToCurrent()">+ Tag</button>
            </div>

            <textarea
              id="editContent"
              class="editor-content"
              placeholder="Write your note here..."
              oninput="onEditorContentInput()"
            ></textarea>

            <div class="editor-footer">
              <span id="saveStateText">All changes saved</span>
              <button class="btn btn-primary" onclick="saveCurrentNote()">Save Note</button>
            </div>
          </div>
        </section>
      </div>
    </main>
  </div>

  <div class="toast" id="toast"></div>

  <script>
    const state = {
      view: "all",
      folder: null,
      tag: null,
      search: "",
      notes: [],
      counts: { all: 0, pinned: 0, archived: 0, tags: [] },
      selectedId: null,
      collapsed: { pinned: false, active: false, archived: false },
      calYear: new Date().getFullYear(),
      calMonth: new Date().getMonth(),
      selectedDay: new Date().getDate(),
      saveTimer: null,
    };

    function showToast(msg) {
      const el = document.getElementById("toast");
      el.textContent = msg;
      el.classList.add("show");
      setTimeout(() => el.classList.remove("show"), 2000);
    }

    async function api(url, options = {}) {
      const res = await fetch(url, {
        headers: { "Content-Type": "application/json" },
        ...options,
      });
      if (!res.ok) {
        const err = await res.json().catch(() => ({ error: res.statusText }));
        throw new Error(err.error || "Request failed");
      }
      return res.json();
    }

    async function refreshNotes() {
      const params = new URLSearchParams();
      params.set("view", state.view);
      if (state.folder) params.set("folder", state.folder);
      if (state.tag) params.set("tag", state.tag);
      if (state.search.trim()) params.set("q", state.search.trim());

      const data = await api("/api/notes?" + params.toString());
      state.notes = data.notes;
      state.counts = data.counts;

      document.getElementById("count-all").textContent = state.counts.all;
      document.getElementById("count-pinned").textContent = state.counts.pinned;
      document.getElementById("count-archived").textContent = state.counts.archived;

      renderTagChips();
      renderSubtitle();
      renderNotesColumn();
      syncEditorSelection();
    }

    function renderSubtitle() {
      let text = "All Active Notes";
      if (state.search.trim()) text = `Search: "${state.search.trim()}"`;
      else if (state.tag) text = `Tag: #${state.tag}`;
      else if (state.folder) text = `Folder: ${state.folder}`;
      else if (state.view === "pinned") text = "Pinned Notes";
      else if (state.view === "archived") text = "Archived Notes";
      document.getElementById("viewSubtitle").textContent = text;
    }

    function renderTagChips() {
      const box = document.getElementById("tagChips");
      box.innerHTML = "";
      if (!state.counts.tags.length) {
        box.innerHTML = '<span style="font-size:11.5px;color:#94a3b8;">No tags yet</span>';
        return;
      }
      for (const t of state.counts.tags) {
        const btn = document.createElement("button");
        btn.className = "chip" + (state.tag === t ? " active" : "");
        btn.textContent = "#" + t;
        btn.onclick = () => {
          state.tag = state.tag === t ? null : t;
          state.folder = null;
          state.view = "all";
          updateNavActive();
          refreshNotes();
        };
        box.appendChild(btn);
      }
    }

    function updateNavActive() {
      for (const id of ["nav-all", "nav-pinned", "nav-archived"]) {
        document.getElementById(id).classList.remove("active");
      }
      for (const id of ["rail-all", "rail-pinned", "rail-archived", "rail-work", "rail-personal"]) {
        document.getElementById(id).classList.remove("active");
      }
      if (!state.folder && !state.tag) {
        const navEl = document.getElementById("nav-" + state.view);
        if (navEl) navEl.classList.add("active");
        const railEl = document.getElementById("rail-" + state.view);
        if (railEl) railEl.classList.add("active");
      } else if (state.folder === "Work") {
        document.getElementById("rail-work").classList.add("active");
      } else if (state.folder === "Personal") {
        document.getElementById("rail-personal").classList.add("active");
      }
    }

    function setView(view) {
      state.view = view;
      state.folder = null;
      state.tag = null;
      updateNavActive();
      refreshNotes();
    }

    function setFolder(folder) {
      state.view = "all";
      state.folder = state.folder === folder ? null : folder;
      state.tag = null;
      updateNavActive();
      refreshNotes();
    }

    function onSearchInput() {
      state.search = document.getElementById("searchInput").value;
      refreshNotes();
    }

    function renderGroup(title, key, items) {
      const wrap = document.createElement("div");
      const header = document.createElement("button");
      header.className = "group-header";
      const arrow = state.collapsed[key] ? "&rsaquo;" : "&or;";
      header.innerHTML = `<span>${arrow}</span><span>${title}</span><span class="count-pill">${items.length}</span>`;
      header.onclick = () => {
        state.collapsed[key] = !state.collapsed[key];
        renderNotesColumn();
      };
      wrap.appendChild(header);

      if (!state.collapsed[key]) {
        const list = document.createElement("div");
        list.className = "group-list";
        if (!items.length) {
          const empty = document.createElement("div");
          empty.className = "empty-box";
          empty.style.padding = "12px";
          empty.textContent = `No notes in ${title.toLowerCase()}.`;
          list.appendChild(empty);
        } else {
          for (const note of items) {
            list.appendChild(buildNoteRow(note));
          }
        }
        wrap.appendChild(list);
      }
      return wrap;
    }

    function buildNoteRow(note) {
      const row = document.createElement("div");
      row.className = "note-row" + (note.id === state.selectedId ? " selected" : "");
      row.onclick = () => selectNote(note.id);

      const grip = document.createElement("span");
      grip.className = "grip";
      grip.textContent = "⋮⋮";

      const pill = document.createElement("span");
      pill.className = "folder-pill" + (note.is_pinned ? " pinned" : "");
      pill.textContent = note.is_pinned ? "★ " + note.folder : note.folder;
      pill.title = "Click to toggle pin";
      pill.onclick = (e) => {
        e.stopPropagation();
        togglePinById(note.id);
      };

      const body = document.createElement("div");
      body.className = "note-row-body";
      const title = document.createElement("div");
      title.className = "note-row-title";
      title.textContent = note.title;
      const preview = document.createElement("div");
      preview.className = "note-row-preview";
      const tagText = note.tags ? `[#${note.tags.split(",").join(" #")}] ` : "";
      preview.textContent = tagText + (note.content || "Empty note") + ` (${note.word_count}w)`;
      body.appendChild(title);
      body.appendChild(preview);

      const actions = document.createElement("div");
      actions.className = "row-actions";

      const archBtn = document.createElement("button");
      archBtn.className = "mini-btn";
      archBtn.textContent = note.is_archived ? "Restore" : "Archive";
      archBtn.onclick = (e) => {
        e.stopPropagation();
        setArchiveById(note.id, !note.is_archived);
      };

      const delBtn = document.createElement("button");
      delBtn.className = "mini-btn del";
      delBtn.textContent = "✕";
      delBtn.title = "Delete note";
      delBtn.onclick = (e) => {
        e.stopPropagation();
        deleteById(note.id);
      };

      actions.appendChild(archBtn);
      actions.appendChild(delBtn);

      row.appendChild(grip);
      row.appendChild(pill);
      row.appendChild(body);
      row.appendChild(actions);
      return row;
    }

    function renderNotesColumn() {
      const col = document.getElementById("notesColumn");
      col.innerHTML = "";

      if (state.view === "archived") {
        col.appendChild(renderGroup("Archived", "archived", state.notes));
        return;
      }

      const pinned = state.notes.filter((n) => n.is_pinned && !n.is_archived);
      const active = state.notes.filter((n) => !n.is_pinned && !n.is_archived);
      if (state.view === "pinned") {
        col.appendChild(renderGroup("Pinned", "pinned", pinned));
      } else {
        col.appendChild(renderGroup("Pinned", "pinned", pinned));
        col.appendChild(renderGroup("Notes", "active", active));
      }
    }

    function syncEditorSelection() {
      const form = document.getElementById("editorForm");
      const empty = document.getElementById("editorEmpty");
      let current = state.notes.find((n) => n.id === state.selectedId);
      if (!current && state.notes.length) {
        current = state.notes[0];
        state.selectedId = current.id;
      }
      if (!current) {
        form.style.display = "none";
        empty.style.display = "block";
        return;
      }
      empty.style.display = "none";
      form.style.display = "flex";
      populateEditor(current);
    }

    function selectNote(noteId) {
      state.selectedId = noteId;
      renderNotesColumn();
      const note = state.notes.find((n) => n.id === noteId);
      if (note) populateEditor(note);
    }

    function populateEditor(note) {
      document.getElementById("editorNoteId").textContent = `Note #${note.id}`;
      document.getElementById("editTitle").value = note.title;
      document.getElementById("editContent").value = note.content || "";

      const folderSelect = document.getElementById("editFolder");
      if (![...folderSelect.options].some((o) => o.value === note.folder)) {
        const opt = document.createElement("option");
        opt.value = note.folder;
        opt.textContent = note.folder;
        folderSelect.appendChild(opt);
      }
      folderSelect.value = note.folder;

      document.getElementById("btnPin").textContent = note.is_pinned ? "Unpin" : "Pin";
      document.getElementById("btnArchive").textContent = note.is_archived ? "Restore" : "Archive";
      document.getElementById("wordCountBadge").textContent = `${note.word_count} words`;
      document.getElementById("updatedAtBadge").textContent = `Updated ${(note.updated_at || "").replace("T", " ")}`;
      document.getElementById("saveStateText").textContent = "All changes saved";

      const tagBox = document.getElementById("editorTags");
      tagBox.innerHTML = "";
      const tags = (note.tags || "").split(",").map((t) => t.trim()).filter(Boolean);
      for (const t of tags) {
        const chip = document.createElement("span");
        chip.className = "tag-chip";
        chip.textContent = "#" + t;
        const x = document.createElement("button");
        x.textContent = "×";
        x.title = "Remove tag";
        x.onclick = () => removeTagFromCurrent(t);
        chip.appendChild(x);
        tagBox.appendChild(chip);
      }
    }

    async function quickCreateNote() {
      const input = document.getElementById("quickTitle");
      const folder = document.getElementById("quickFolder").value;
      const title = input.value.trim() || "Untitled";
      const created = await api("/api/notes", {
        method: "POST",
        body: JSON.stringify({
          title,
          content: "",
          folder,
          is_pinned: state.view === "pinned",
        }),
      });
      input.value = "";
      state.selectedId = created.note.id;
      if (state.view === "archived") state.view = "all";
      updateNavActive();
      await refreshNotes();
      showToast("Note created");
    }

    function onEditorContentInput() {
      const title = document.getElementById("editTitle").value;
      const content = document.getElementById("editContent").value;
      const words = `${title} ${content}`.trim().split(/\s+/).filter(Boolean).length;
      document.getElementById("wordCountBadge").textContent = `${words} words`;
      scheduleAutosave();
    }

    function scheduleAutosave() {
      document.getElementById("saveStateText").textContent = "Saving...";
      clearTimeout(state.saveTimer);
      state.saveTimer = setTimeout(saveCurrentNote, 500);
    }

    async function saveCurrentNote() {
      if (!state.selectedId) return;
      clearTimeout(state.saveTimer);
      const title = document.getElementById("editTitle").value;
      const content = document.getElementById("editContent").value;
      const folder = document.getElementById("editFolder").value;
      await api(`/api/notes/${state.selectedId}`, {
        method: "PUT",
        body: JSON.stringify({ title, content, folder }),
      });
      document.getElementById("saveStateText").textContent = "All changes saved";
      await refreshNotes();
    }

    async function togglePinById(noteId) {
      await api(`/api/notes/${noteId}/pin`, { method: "POST" });
      await refreshNotes();
      showToast("Updated pin");
    }

    async function toggleCurrentPin() {
      if (!state.selectedId) return;
      await togglePinById(state.selectedId);
    }

    async function setArchiveById(noteId, archive) {
      await api(`/api/notes/${noteId}/${archive ? "archive" : "unarchive"}`, { method: "POST" });
      await refreshNotes();
      showToast(archive ? "Note archived" : "Note restored");
    }

    async function toggleCurrentArchive() {
      const current = state.notes.find((n) => n.id === state.selectedId);
      if (!current) return;
      await setArchiveById(current.id, !current.is_archived);
    }

    async function deleteById(noteId) {
      await api(`/api/notes/${noteId}`, { method: "DELETE" });
      if (state.selectedId === noteId) state.selectedId = null;
      await refreshNotes();
      showToast("Note deleted");
    }

    async function deleteCurrentNote() {
      if (!state.selectedId) return;
      await deleteById(state.selectedId);
    }

    async function addTagToCurrent() {
      if (!state.selectedId) return;
      const input = document.getElementById("newTagInput");
      const tag = input.value.trim();
      if (!tag) return;
      await api(`/api/notes/${state.selectedId}/tags`, {
        method: "POST",
        body: JSON.stringify({ tag }),
      });
      input.value = "";
      await refreshNotes();
      showToast(`Added #${tag.toLowerCase()}`);
    }

    async function removeTagFromCurrent(tag) {
      if (!state.selectedId) return;
      await api(`/api/notes/${state.selectedId}/tags/${encodeURIComponent(tag)}`, {
        method: "DELETE",
      });
      await refreshNotes();
    }

    async function seedDemoNotes() {
      await api("/api/demo", { method: "POST" });
      await refreshNotes();
      showToast("Demo notes ready");
    }

    function downloadExport(fmt) {
      window.location.href = `/api/export?format=${fmt}`;
    }

    /* Live Analog Clock matching reference */
    function drawClock() {
      const canvas = document.getElementById("analogClock");
      const ctx = canvas.getContext("2d");
      const r = canvas.width / 2;
      const now = new Date();

      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.save();
      ctx.translate(r, r);

      // Tick marks
      for (let i = 0; i < 60; i++) {
        const ang = (i * Math.PI) / 30;
        const isHour = i % 5 === 0;
        const inner = isHour ? r - 9 : r - 6;
        const outer = r - 3;
        ctx.beginPath();
        ctx.moveTo(Math.sin(ang) * inner, -Math.cos(ang) * inner);
        ctx.lineTo(Math.sin(ang) * outer, -Math.cos(ang) * outer);
        ctx.strokeStyle = isHour ? "#64748b" : "#cbd5e1";
        ctx.lineWidth = isHour ? 1.5 : 1;
        ctx.stroke();
      }

      const sec = now.getSeconds();
      const min = now.getMinutes() + sec / 60;
      const hr = (now.getHours() % 12) + min / 60;

      // Hour hand
      drawHand(ctx, (hr * Math.PI) / 6, r * 0.48, 2.6, "#0f172a");
      // Minute hand
      drawHand(ctx, (min * Math.PI) / 30, r * 0.70, 2.0, "#0f172a");
      // Second hand
      drawHand(ctx, (sec * Math.PI) / 30, r * 0.78, 1.0, "#94a3b8");

      ctx.beginPath();
      ctx.arc(0, 0, 3.2, 0, Math.PI * 2);
      ctx.fillStyle = "#0f172a";
      ctx.fill();
      ctx.restore();

      const h = now.getHours();
      const m = String(now.getMinutes()).padStart(2, "0");
      const ampm = h >= 12 ? "pm" : "am";
      const h12 = h % 12 || 12;
      document.getElementById("digitalTime").textContent = `${h12}:${m}${ampm}`;

      const days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
      const months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
      const d = now.getDate();
      const suf = d % 10 === 1 && d !== 11 ? "st" : d % 10 === 2 && d !== 12 ? "nd" : d % 10 === 3 && d !== 13 ? "rd" : "th";
      document.getElementById("digitalDate").textContent = `${days[now.getDay()]}, ${d}${suf} ${months[now.getMonth()]}`;
    }

    function drawHand(ctx, ang, len, width, color) {
      ctx.beginPath();
      ctx.moveTo(0, 0);
      ctx.lineTo(Math.sin(ang) * len, -Math.cos(ang) * len);
      ctx.strokeStyle = color;
      ctx.lineWidth = width;
      ctx.lineCap = "round";
      ctx.stroke();
    }

    /* Interactive Calendar */
    function renderCalendar() {
      const monthNames = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
      ];
      document.getElementById("calTitle").textContent = `${monthNames[state.calMonth]} ${state.calYear}`;

      const grid = document.getElementById("calGrid");
      grid.innerHTML = "";
      for (const wd of ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]) {
        const el = document.createElement("div");
        el.className = "cal-weekday";
        el.textContent = wd;
        grid.appendChild(el);
      }

      const first = new Date(state.calYear, state.calMonth, 1);
      const startOffset = (first.getDay() + 6) % 7;
      const daysInMonth = new Date(state.calYear, state.calMonth + 1, 0).getDate();
      const prevDays = new Date(state.calYear, state.calMonth, 0).getDate();
      const today = new Date();

      for (let i = startOffset - 1; i >= 0; i--) {
        const d = document.createElement("button");
        d.className = "cal-day muted";
        d.textContent = prevDays - i;
        grid.appendChild(d);
      }

      for (let day = 1; day <= daysInMonth; day++) {
        const btn = document.createElement("button");
        const isToday =
          day === today.getDate() &&
          state.calMonth === today.getMonth() &&
          state.calYear === today.getFullYear();
        btn.className = "cal-day" + (isToday ? " today" : "") + (day === state.selectedDay ? " selected" : "");
        btn.textContent = day;
        btn.onclick = () => {
          state.selectedDay = day;
          renderCalendar();
        };
        grid.appendChild(btn);
      }

      const totalCells = startOffset + daysInMonth;
      const trailing = (7 - (totalCells % 7)) % 7;
      for (let t = 1; t <= trailing; t++) {
        const d = document.createElement("button");
        d.className = "cal-day muted";
        d.textContent = t;
        grid.appendChild(d);
      }
    }

    function shiftMonth(delta) {
      state.calMonth += delta;
      if (state.calMonth < 0) {
        state.calMonth = 11;
        state.calYear -= 1;
      } else if (state.calMonth > 11) {
        state.calMonth = 0;
        state.calYear += 1;
      }
      renderCalendar();
    }

    drawClock();
    setInterval(drawClock, 1000);
    renderCalendar();
    refreshNotes();
  </script>
</body>
</html>
"""
