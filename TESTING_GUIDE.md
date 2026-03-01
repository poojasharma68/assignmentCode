# Testing Guide for Text Node Functionality

## Setup Instructions

### 1. Install Dependencies (if not already installed)
```bash
cd frontend
npm install
```

### 2. Start the Development Server
```bash
npm start
```

The application should open in your browser at `http://localhost:3000`

---

## Testing Part 3: Text Node Functionality

### Test 1: Dynamic Width Resizing

**Steps:**
1. Drag a "Text" node from the toolbar onto the canvas
2. Click on the textarea inside the Text node
3. Type a short text: `"Hello"`
4. **Observe:** The node should be at its minimum width (~220px)
5. Type a very long line: `"This is a very long line of text that should make the node wider"`
6. **Observe:** The node width should increase to accommodate the longer text
7. Delete the text and type multiple short lines
8. **Observe:** The width should shrink back down

**Expected Result:** Node width dynamically adjusts between 220px (minimum) and 500px (maximum) based on the longest line of text.

---

### Test 2: Dynamic Height Resizing

**Steps:**
1. In the same Text node, press `Enter` to create a new line
2. Type: `"Line 1"`
3. Press `Enter` again and type: `"Line 2"`
4. Continue adding lines: `"Line 3"`, `"Line 4"`, etc.
5. **Observe:** The node height should increase as you add more lines
6. Delete lines by pressing `Backspace`
7. **Observe:** The node height should decrease as you remove lines

**Expected Result:** Node height dynamically adjusts based on the number of lines in the textarea.

---

### Test 3: Variable Extraction - Single Variable

**Steps:**
1. Create a new Text node (or clear the existing one)
2. In the textarea, type: `"Hello {{name}}"`
3. **Observe:** A new handle (connection point) should appear on the LEFT side of the node
4. The handle should be positioned vertically along the left edge
5. **Verify:** The handle corresponds to the variable `name`

**Expected Result:** One input handle appears on the left side for the variable `name`.

---

### Test 4: Variable Extraction - Multiple Variables

**Steps:**
1. In the Text node textarea, type: `"Hello {{name}}, you are {{age}} years old"`
2. **Observe:** Two handles should appear on the LEFT side of the node
3. The handles should be positioned evenly along the left edge
4. **Verify:** One handle for `name`, one for `age`

**Expected Result:** Multiple input handles appear, one for each unique variable.

---

### Test 5: Variable Extraction - Duplicate Variables

**Steps:**
1. In the Text node, type: `"Hello {{name}}, welcome {{name}}"`
2. **Observe:** Only ONE handle should appear (not two)
3. **Verify:** The variable `name` appears twice in the text, but only one handle is created

**Expected Result:** Duplicate variable names only create one handle.

---

### Test 6: Variable Extraction - Invalid Variable Names

**Steps:**
1. Try typing invalid variable patterns:
   - `"{{123invalid}}"` - starts with number (should NOT create handle)
   - `"{{valid-name}}"` - contains hyphen (should NOT create handle)
   - `"{{valid_name}}"` - valid (SHOULD create handle)
   - `"{{$special}}"` - valid (SHOULD create handle)
   - `"{{_underscore}}"` - valid (SHOULD create handle)

**Expected Result:** Only valid JavaScript variable names create handles.

---

### Test 7: Variable Extraction - Whitespace Handling

**Steps:**
1. Type: `"Hello {{  name  }}"` (with spaces)
2. **Observe:** Should create a handle for `name` (spaces are ignored)
3. Type: `"Hello {{name}}"`
4. **Observe:** Same handle should remain (both patterns match the same variable)

**Expected Result:** Whitespace around variable names is ignored.

---

### Test 8: Real-time Updates

**Steps:**
1. Start with: `"Hello {{name}}"`
2. **Observe:** One handle appears
3. Add more text: `"Hello {{name}}, you are {{age}} years old"`
4. **Observe:** A second handle appears immediately
5. Remove the `{{age}}` part
6. **Observe:** The second handle disappears immediately
7. Change `{{name}}` to `{{firstName}}`
8. **Observe:** The handle updates (old handle disappears, new one appears)

**Expected Result:** Handles update in real-time as you type, add, or remove variables.

---

### Test 9: Connecting Variables to Other Nodes

**Steps:**
1. Drag an "Input" node onto the canvas
2. Drag a "Text" node onto the canvas
3. In the Text node, type: `"Hello {{name}}"`
4. **Observe:** A handle appears on the left side of the Text node
5. Click and drag from the Output handle (right side) of the Input node
6. Connect it to the Input handle (left side) of the Text node that corresponds to `name`
7. **Observe:** A connection line should be created

**Expected Result:** You can connect other nodes' outputs to the variable handles on the Text node.

---

### Test 10: Complex Text with Multiple Variables

**Steps:**
1. Type a complex text with multiple variables:
   ```
   "Hello {{firstName}} {{lastName}},
   You are {{age}} years old.
   Your email is {{email}}."
   ```
2. **Observe:** 
   - Four handles should appear on the left side
   - Node height should increase to accommodate multiple lines
   - Node width should adjust based on the longest line
3. **Verify:** All four variables (`firstName`, `lastName`, `age`, `email`) have handles

**Expected Result:** Multiple variables across multiple lines work correctly.

---

## Visual Indicators to Look For

### ✅ Working Correctly:
- Node width changes as you type longer/shorter text
- Node height changes as you add/remove lines
- Handles appear on the LEFT side when you type `{{variableName}}`
- Handles disappear when you remove variables
- Handles are evenly spaced along the left edge
- Textarea auto-resizes to fit content
- Node dimensions update smoothly without flickering

### ❌ Issues to Watch For:
- Handles not appearing when typing `{{variable}}`
- Node not resizing when text changes
- Handles appearing on the wrong side (right instead of left)
- Multiple handles for the same variable
- Node dimensions not updating
- Textarea not auto-resizing

---

## Quick Test Checklist

- [ ] Node width increases with longer text
- [ ] Node width decreases with shorter text
- [ ] Node height increases with more lines
- [ ] Node height decreases with fewer lines
- [ ] Single variable `{{name}}` creates one handle
- [ ] Multiple variables create multiple handles
- [ ] Duplicate variables create only one handle
- [ ] Invalid variable names don't create handles
- [ ] Handles appear on the LEFT side
- [ ] Handles update in real-time
- [ ] Can connect other nodes to variable handles
- [ ] Textarea auto-resizes

---

## Troubleshooting

### If handles don't appear:
- Make sure you're using double curly brackets: `{{variable}}` not `{variable}` or `[variable]`
- Check that the variable name is valid (starts with letter, underscore, or $)
- Verify the Text node is selected/active

### If node doesn't resize:
- Make sure you're typing in the textarea (not just clicking the node)
- Check browser console for any errors
- Try refreshing the page

### If connections don't work:
- Make sure you're dragging from an output handle (right side) to an input handle (left side)
- Verify the handles are visible and clickable
- Check that both nodes are fully rendered

---

## Browser Compatibility

Tested and should work on:
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)

If you encounter issues, check the browser console (F12) for error messages.
