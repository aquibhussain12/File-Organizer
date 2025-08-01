<h1>🗂️ Advanced File Organizer</h1>

<p>A powerful utility to automatically organize messy folders by sorting files into categorized subfolders like <code>Documents</code>, <code>Images</code>, <code>Videos</code>, <code>Code</code>, and more. Includes a <strong>dry-run preview</strong>, <strong>undo functionality</strong>, <strong>detailed logging</strong>, and a user-friendly menu interface.</p>

<hr/>

<h2>🚀 Features</h2>
<ul>
  <li>✅ Organize files into categories by extension</li>
  <li>🔍 Preview mode (no files are moved)</li>
  <li>🔄 Undo last organization using a saved log</li>
  <li>🧠 Smart duplicate handling (avoids overwriting)</li>
  <li>📝 JSON-based log for each action</li>
  <li>🛑 Skips system and hidden files (<code>.DS_Store</code>, <code>Thumbs.db</code>, etc.)</li>
  <li>🗑️ Cleans up empty folders on undo</li>
  <li>📊 Console-based progress updates</li>
  <li>💼 Portable .exe for Windows — no installation required</li>
</ul>

<hr/>

<h2>📁 Categories</h2>
<p>Files are automatically sorted into these folders:</p>
<ul>
  <li><code>Documents</code></li>
  <li><code>Images</code></li>
  <li><code>Videos</code></li>
  <li><code>Music</code></li>
  <li><code>Archives</code></li>
  <li><code>Executables</code></li>
  <li><code>Code</code></li>
  <li><code>PDFs</code></li>
  <li><code>Fonts</code></li>
  <li><code>3D_Models</code></li>
  <li><code>Others</code> (uncategorized or unknown extensions)</li>
</ul>


</table>

<hr/>

<h2>📦 How to Use</h2>

<h3>✅ Download</h3>
<ul>
  <li>Get the latest version from the <a href="https://github.com/YourUsername/advanced-file-organizer/releases">Releases</a> page.</li>
  <li>Run <code>file_organizer.exe</code> (no Python needed).</li>
</ul>

<h3>🖥️ Menu Options</h3>
<pre><code>🗂️  ADVANCED FILE ORGANIZER
========================================
1. Organize files
2. Preview organization (dry run)
3. Undo last organization
4. Exit
</code></pre>

<h3>📌 Example</h3>
<pre><code>Enter your choice (1-4): 1
Enter the path of the folder: C:\Users\You\Downloads
</code></pre>

<p>Your folder will now contain neatly organized subfolders based on file types.</p>

<hr/>

<h2>⏪ Undo Functionality</h2>
<p>Each run logs moved files into <code>organization_log.json</code>.</p>
<p>To undo the last organization:</p>
<ul>
  <li>Re-run the tool.</li>
  <li>Choose option <code>3</code> from the menu.</li>
</ul>

<p>The tool will:</p>
<ul>
  <li>Move files back to their original location</li>
  <li>Remove empty folders</li>
  <li>Delete the log file</li>
</ul>

<hr/>

<h2>🛠️ Build from Source</h2>

<h4>Prerequisites:</h4>
<ul>
  <li>Python 3.8+</li>
  <li><a href="https://www.pyinstaller.org/">PyInstaller</a></li>
</ul>

<h4>Steps:</h4>
<pre><code>git clone https://github.com/YourUsername/advanced-file-organizer.git
cd advanced-file-organizer
pip install pyinstaller
pyinstaller --onefile file_organizer.py
</code></pre>

<p>You’ll find the <code>.exe</code> inside the <code>dist/</code> directory.</p>

<hr/>

<h2>💻 Requirements</h2>
<ul>
  <li>✅ Windows 10 or 11</li>
  <li>❌ No installation needed</li>
  <li>❌ No external dependencies required at runtime</li>
</ul>

<hr/>

<h2>📃 License</h2>
<p>This project is licensed under the MIT License.</p>

<hr/>

<h2>🙋‍♂️ Author</h2>
<p>Made with 🧠 and 💡 by <strong>Aquib Hussain</strong></p>
<p><a href="https://github.com/aquibhussain12">GitHub Profile</a></p>
