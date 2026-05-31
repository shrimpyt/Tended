## 2026-05-31 - Replace un-focusable labels with buttons for hidden inputs
**Learning:** When using `<label>` to wrap text and trigger a visually hidden file input, keyboard users cannot focus the label to activate it via space/enter. Replacing the `<label>` with a `<button>` ensures proper accessibility and keyboard focus support for the element.
**Action:** Use a `<button type="button">` with an `onClick` handler that invokes `ref.current?.click()` on a hidden `<input type="file" />`. Don't forget `type="button"` to avoid unintentional form submits.
