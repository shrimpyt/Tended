import re

with open('tended-web/components/ReceiptScanModal.tsx', 'r') as f:
    content = f.read()

# Add useRef to import
content = content.replace("import React, { useState } from 'react';", "import React, { useState, useRef } from 'react';")

# Add refs
content = re.sub(
    r'(const \[step, setStep\] = useState<Step>\(\'pick\'\);)',
    r'const cameraInputRef = useRef<HTMLInputElement>(null);\n  const galleryInputRef = useRef<HTMLInputElement>(null);\n  \1',
    content
)

# Replace label 1
label1 = '''<label className="w-full py-3 rounded-xl bg-primary-blue text-white font-semibold text-sm text-center cursor-pointer hover:bg-primary-blue/90 transition-colors">
              Take Photo
              <input type="file" accept="image/*" capture="environment" className="hidden" onChange={handleFileChange} />
            </label>'''

button1 = '''<button type="button" onClick={() => cameraInputRef.current?.click()} className="w-full py-3 rounded-xl bg-primary-blue text-white font-semibold text-sm text-center hover:bg-primary-blue/90 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-blue focus-visible:ring-offset-2 focus-visible:ring-offset-background">
              Take Photo
            </button>
            <input ref={cameraInputRef} type="file" accept="image/*" capture="environment" className="hidden" onChange={handleFileChange} />'''

# Replace label 2
label2 = '''<label className="w-full py-3 rounded-xl bg-surface-elevated border border-border text-foreground font-medium text-sm text-center cursor-pointer hover:bg-white/5 transition-colors">
              Choose from Library
              <input type="file" accept="image/*" className="hidden" onChange={handleFileChange} />
            </label>'''

button2 = '''<button type="button" onClick={() => galleryInputRef.current?.click()} className="w-full py-3 rounded-xl bg-surface-elevated border border-border text-foreground font-medium text-sm text-center hover:bg-white/5 transition-colors focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-blue focus-visible:ring-offset-2 focus-visible:ring-offset-background">
              Choose from Library
            </button>
            <input ref={galleryInputRef} type="file" accept="image/*" className="hidden" onChange={handleFileChange} />'''

content = content.replace(label1, button1)
content = content.replace(label2, button2)

with open('tended-web/components/ReceiptScanModal.tsx', 'w') as f:
    f.write(content)
