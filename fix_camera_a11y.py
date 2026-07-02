import re

with open('tended-web/components/CameraInventoryModal.tsx', 'r') as f:
    content = f.read()

# Add galleryInputRef
content = re.sub(
    r'(const fileInputRef = useRef<HTMLInputElement>\(null\);)',
    r'\1\n  const galleryInputRef = useRef<HTMLInputElement>(null);',
    content
)

# Replace label with button
label = '''<label
              htmlFor="camera-gallery-input"
              className="w-full py-3 rounded-xl bg-surface-elevated border border-border text-foreground font-medium text-sm text-center cursor-pointer hover:bg-white/5 transition-colors"
            >
              Choose from Library
            </label>'''

button = '''<button
              type="button"
              onClick={() => galleryInputRef.current?.click()}
              className="w-full py-3 rounded-xl bg-surface-elevated border border-border text-foreground font-medium text-sm text-center hover:bg-white/5 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-blue focus-visible:ring-offset-2 focus-visible:ring-offset-background"
            >
              Choose from Library
            </button>'''

content = content.replace(label, button)

# Add ref to input
input_old = '''<input
              type="file"
              accept="image/*"
              id="camera-gallery-input"
              className="hidden"
              onChange={handleFileChange}
            />'''

input_new = '''<input
              ref={galleryInputRef}
              type="file"
              accept="image/*"
              className="hidden"
              onChange={handleFileChange}
            />'''

content = content.replace(input_old, input_new)


with open('tended-web/components/CameraInventoryModal.tsx', 'w') as f:
    f.write(content)
