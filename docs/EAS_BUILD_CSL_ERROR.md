# EAS Build Error: "package.json does not exist in /CSL"

## Problem
EAS build is failing with error: `package.json does not exist in /CSL`

This error appears in:
- Pre-install hook
- Build error hook
- Build complete hook

## Root Cause
EAS is trying to access `/CSL/package.json`, which is a Windows workspace path (`C:\CSL`). This suggests that somewhere in the build process, a hardcoded Windows path is being used.

## Possible Causes

1. **Git Configuration**: Git might have a worktree or path configuration pointing to `/CSL`
2. **Project Archive**: When EAS archives the project, it might be preserving Windows paths in metadata
3. **Build Scripts**: A script might be using `process.cwd()` or `__dirname` that resolves to the Windows path
4. **EAS Hooks**: Custom EAS build hooks might be referencing the Windows path

## Solutions Tried

1. ✅ Updated `metro.config.js` to use `process.cwd()` instead of `__dirname`
2. ✅ Created `.easignore` to exclude Windows-specific files
3. ❌ Attempted to fix `android/app/build.gradle` (rejected by user)

## Next Steps to Try

### Option 1: Check Git Configuration
```bash
git config --list | grep -i "csl\|path\|worktree"
```

If you find any references to `/CSL` or `C:\CSL`, remove them:
```bash
git config --unset <key>
```

### Option 2: Re-clone Repository
The issue might be in Git metadata. Try:
1. Create a fresh clone of the repository
2. Build from the fresh clone

### Option 3: Check for Hidden Files
Look for any hidden files that might contain the path:
```bash
# Windows PowerShell
Get-ChildItem -Path . -Force | Where-Object { $_.Name -like "*eas*" -or $_.Name -like "*hook*" }
```

### Option 4: Contact EAS Support
If the issue persists, this might be a bug in EAS's project archiving. Contact Expo support with:
- Build ID: `8608e9e9-e1ff-49b8-a914-71e12c2f0e57`
- Error message: `package.json does not exist in /CSL`
- Your project structure

### Option 5: Try Building from a Different Directory
1. Clone the repo to a different location (e.g., `C:\Projects\ClickSilog`)
2. Build from there to see if the path changes

## Current Status
- Metro config fixed
- `.easignore` created
- Still investigating root cause

---

**Note**: The `/CSL` path suggests the build system is somehow picking up your Windows workspace path. This shouldn't happen in normal EAS builds, so there might be a configuration issue or a bug in EAS's project archiving.

