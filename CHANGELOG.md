# Changelog

## v0.10.1

### Changes
- **New logo:** a hooded stranger with a question mark for a face, rising from your book of good and bad players. You'll see it on the minimap button and in the game's addon list.

## v0.10.0

### New Features
- **Who's here when you join:** join a group with players from your Database in it and a window lists them with their rating, tags and note. Blacklisted players come first; a big raid shows ten and counts the rest. It doesn't open for a group you started yourself, or after logging in or `/reload`. On by default (Settings > Alerts > Popup When I Join).
- **Test button** next to that setting shows the popup right away, with your most recently seen players (or examples while your Database is empty).

### Changes
- The known-player alert popup is a little wider and now shows tags too.

## v0.9.2

### Bug Fixes
- Fixed "Known player joined your group" firing for almost everyone who joined. Players still waiting in your Inbox no longer count as known; only players you've rated, noted, tagged or linked do.
- Fixed players being announced as joining again after a zone change, or after you rated them mid-run. Join and leave alerts now compare against who was actually in the group.

## v0.9.1

### Bug Fixes
- Fixed the alert sound picker overlapping its "Sound" label and the Test button in the settings on WoW Forever and Midnight.

## v0.9.0

### New Features
- **Groups tab:** every group you've been in, with when, how long, where you went and who was there. Add a group note, show its players in the Database tab, or forget it. Regrouping with the same people within 30 minutes continues the same group.
- **Rate your group:** when a group ends, a card lists everyone in it with a row of rating buttons. It waits until you're out of combat, says how to turn it off, and can also be opened with `/wtfay recap` or from the Groups tab. On by default (Settings > General).
- **Tags and nicknames:** ten built-in tags (Good tank, Helpful, Run again, Ninja looter, ...) plus up to 20 of your own, which you can rename or delete; and a private nickname per player. They show in the list, detail panel and tooltips, and search finds them.
- **One window to rate, tag and write a note:** the rating window now shows every tag as a button and has a note box, so it's no longer a two-step process.
- **Roles:** the role the game reports (Tank / Healer / DPS) is saved with each encounter and shown in tooltips and the history. It is never guessed from class.
- **Import preview:** before importing, see how many players are new, how many you already know (and how many of those are rated differently), and any lines that couldn't be read.
- **New filters:** Last Group (everyone from your latest group, Inbox players included), tags, and last seen (7 / 30 days).
- **Show Private Notes** (Settings > Display): hide notes, tags and nicknames from tooltips, for streaming.
- The game's right-click menu entry now shows the rating you gave someone.

### Changes
- Battlegrounds and arenas are no longer recorded, so random PvP teams don't flood your Inbox.
- Replace All on import now needs two clicks.
- Closing the note editor without Save keeps what you typed as a draft; only Cancel throws it away.
- Exports now include tags and nicknames. Older versions ignore them when importing.
- New installs start with an empty database instead of example players.

### Bug Fixes
- Fixed duplicate encounter entries: moving between zones while grouped logged the same group again. Existing duplicates are merged automatically on first load.
- Fixed the rating window's text being cut off by its buttons.

## v0.8.1

### Compatibility
- Re-release for the WoW Forever launch (1.60.1, Interface 16001). No functional changes since v0.8.0.

## v0.8.0

### New Features
- Added WoW Forever and Midnight compatibility alongside TBC Anniversary through a shared client compatibility layer.
- Added support for Forever character surnames, client-specific player keys, and migration of existing saved player data.
- Added native game window styling on modern clients, a live-switchable dark style, and an Addon Compartment entry.
- Added optional player detail enrichment via `/who`, tooltip options, and a rate/note entry in supported player context menus.
- Expanded encounter details with location and level information, including where you first met a player.

### UI
- Moved configuration into a Settings tab in the main window, alongside Database and Inbox, with scrollable General, Alerts, and Display sections.
- Added Back navigation to the preceding tab; settings shortcuts now open the embedded configuration.
- Updated modern-client player lists with native scrolling, improved column alignment, and mouse-wheel support.
- Kept the in-game AddOns settings page synchronized with every addon setting and added right-click reset for toggles.

### Compatibility
- Updated manifests for WoW Forever (16001), Midnight (120100), and TBC Anniversary (20506).
- Isolated client-specific menus, tooltips, settings registration, and protected-value handling in `Compat.lua`.

## v0.7.1

### Compatibility
- Updated for TBC Classic 2.5.6 (Interface 20506)

## v0.7.0

### UI
- **Redesigned filter bar with pill buttons** — segmented, click-to-select controls with a modern dark/cyan look, replacing the old cycle-through buttons
- **Database / Inbox tabs** are now pills
- **Source filter** is now a row of pills (All · Raid · Dungeon · Group · Manual) — click a source directly instead of cycling through them
- **"My Group" filter** is now a single toggle pill
- Rating and Class filters restyled to match the new palette

## v0.6.0

### New Features
- **Group/Raid Filter** — New "My Group" toggle button in the filter bar shows only players currently in your group or raid, with their rating and notes
- **Inbox Purge All** — Clear the entire inbox at once with a confirmation dialog
- **Rate + Note in One Step** — Rating an inbox player now automatically opens the note editor, so you can rate and annotate in a single flow

## v0.5.3

### Bug Fixes
- Fixed Last Seen and Source columns — Last Seen now displays in its own column instead of being merged with Source
- Rating column now shows only the rating number

## v0.5.2

### Improvements
- Version bump with clean commit history

## v0.5.1

### Improvements
- Chat notification when new players are added to the inbox
- Chat reminder with inbox count when leaving a group
- Alert popup panel now disabled by default for new installs

## v0.5.0

### New Features
- **Player Inbox** — New players are now collected in a review queue instead of going straight into your database. Rate or add a note to move them to the database, or dismiss them entirely. Dismissed players reappear if you group with them again.
- **Inbox Tab** — Main window now has "Database" and "Inbox" tabs with a prominent badge count showing pending players
- **Tabbed Settings** — Settings panel split into 3 tabs (General, Alerts, Display) for a cleaner layout
- **Alert Trigger Settings** — 3 new checkboxes to control when alerts fire: player joins, player leaves, or when you join a group with known players
- **Default Sort: Last Seen** — Player list now defaults to sorting by last seen (newest first)

### Improvements
- Improved settings panel spacing to prevent text overlap
- Settings panel is more compact thanks to the tabbed layout
- Stats and export now correctly exclude inbox (pending) players

## v0.4.2

### New Features
- **Multi-Source Tracking** — Players now show all sources they've been seen in (e.g. "Group, Dungeon") instead of only the most recent one
- **Source filter** matches any source a player has ever been seen in
- **Stats panel** counts players in all their source categories
- **Edit Note: Enter to Save** — Press Enter to save notes instead of clicking the button
- **Edit Note: Escape to Cancel** — Press Escape to close the note editor

### Bug Fixes
- Fixed duplicate dungeon encounters from wipes/corpse runs — same instance now only logs one encounter per player
- Fixed non-instanced encounters (group) logging duplicates within 30 minutes
- Fixed alert popup firing when group members leave (now only triggers on genuine new arrivals)
- Improved alert anti-spam: session-based tracking prevents re-alerting for temporarily unscannable players

## v0.4.1

### Bug Fixes
- Fixed known-player alert firing when members leave the party or raid (now only triggers when someone joins)
- Fixed export panel showing blank text — the pipe separator conflicted with WoW's escape characters (switched to tab-separated V2 format)

## v0.4.0

### New Features
- **Known Player Alerts** — Get notified in chat when known players join your group or raid
- **Alert Popup Panel** — Visual popup at the top of your screen showing known players with ratings and notes
- **Blacklist Warning** — Blacklisted players trigger a prominent red alert with urgent sound
- **Alert Sound** — Configurable sound notification with 7 sound choices (Quest Complete, Ready Check, Raid Warning, Map Ping, Auction Open, PvP Enter Queue, Loot Coin)
- **Sound Picker** — Dropdown selector with preview button in both Settings panels
- **Skip Guild Members** — Option to suppress alerts for guild members
- **Alert Popup Toggle** — Choose between chat-only alerts or chat + popup panel

### Bug Fixes
- Fixed alert popup re-triggering on level-ups and zone changes (only alerts when group composition actually changes)
- Fixed anti-spam fingerprint not clearing on group disband

## v0.3.0

### New Features
- **Database Stats** — Popup showing total players, average rating, rating/source breakdowns, total encounters
- **Backup & Restore** — Automatic backup before Replace All imports, with `/wtfay restore` to undo (keeps up to 3 backups)
- **Color-Coded Rows** — Player rows subtly tinted by rating (red, orange, grey, green, gold)
- **Minimap Button** — Draggable icon on the minimap for quick access (left-click opens panel, right-click opens settings)
- **Help Panel** — In-app scrollable guide with tips, commands, and macro recommendations
- **Import/Export** — Share your database with friends via copy-paste (merge or replace modes)
- **Version Display** — Version shown in settings, login message, and help panel
- **Blizzard Settings Integration** — Settings available in Interface > AddOns > WTFAY

### Initial Features (from earlier development)
- Player database with auto-tracking of party, dungeon, and raid members
- Rating system (-3 to +5) with color-coded indicators
- Personal notes on any player
- Encounter history with zone names
- Search and filter by name, rating, source, class
- Sortable columns (name, level, class, source, last seen, rating)
- Tooltip integration showing ratings and notes on hover
- Right-click context menu (whisper, invite, rate, edit notes, remove)
- Slash commands for all operations (`/wtfay help` for full list)
