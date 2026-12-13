# REM PvP

Client-side Fabric utility mod for Minecraft Java 1.21.11.

## Features

- Sound activity log with approximate direction and distance for sound events your client receives.
- Block-breaking progress events from server updates.
- Block-particle activity notifications.
- Observable redstone mechanism block updates.
- Nearby entity counts for arrows, wind charges, TNT minecarts, ordinary minecarts, and armor stands.
- Loaded-terrain anomaly scoring (an estimate, not proof that a structure is player-made).
- A nearby escape-site suitability suggestion based on existing air space, cover, side protection, and water access.
- Persistent custom waypoints.
- Water-bucket inventory reminder.
- Compact HUD; no Player ESP and no automatic tunnel construction.

## Client commands

- `/rempvp hud` — toggle the HUD.
- `/rempvp scan` — refresh entity, terrain, and escape-site analysis.
- `/rempvp status` — show current aggregate counts.
- `/remwp add <name>` — save your current coordinates as a named waypoint.
- `/remwp list` — list saved waypoints.
- `/remwp delete <name>` — delete a waypoint.
- `/remwp clear` — delete all saved waypoints.

Waypoints are stored in `.minecraft/config/rempvp-waypoints.txt`.

## Limits

This mod only analyzes client-side data and currently loaded chunks/entities. It cannot inspect unloaded chunks, server-only data, hidden inventories, or events the server does not send to your client. Sound positions are approximate and may not identify the source. Terrain scores can produce false positives. The escape-site feature only suggests existing locations; it never mines or places blocks.

## Build

Requires JDK 21. From this directory run:

```bash
gradle build
```

The remapped mod JAR is written to `build/libs/REM-PvP-1.0.0.jar`.
