import os
import shutil
import json
import datetime
from pathlib import Path


# Define file type categories
FILE_CATEGORIES = {
    "Documents": ['.doc', '.docx', '.txt', '.xls', '.xlsx', '.ppt', '.pptx', '.rtf', '.odt'],
    "Images": ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.tiff', '.ico'],
    "Videos": ['.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv', '.webm', '.m4v'],
    "Music": ['.mp3', '.wav', '.aac', '.flac', '.ogg', '.wma', '.m4a'],
    "Archives": ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz'],
    "Executables": ['.exe', '.msi', '.bat', '.cmd', '.app', '.deb', '.rpm'],
    "Code": ['.py', '.js', '.java', '.cpp', '.html', '.css', '.c', '.php', '.json', '.xml', '.sql', '.sh'],
    "PDFs": ['.pdf'],
    "Fonts": ['.ttf', '.otf', '.woff', '.woff2'],
    "3D_Models": ['.obj', '.fbx', '.blend', '.3ds', '.stl'],
}

# Files to exclude from organization (system/hidden files)
EXCLUDED_FILES = {
    '.DS_Store', 'Thumbs.db', 'desktop.ini', '.gitignore', 
    '.htaccess', '.env', 'LICENSE', 'README'
}

# Extensions for files without extensions but with known names
SPECIAL_FILES = {
    'README': 'Documents',
    'LICENSE': 'Documents',
    'Dockerfile': 'Code',
    'Makefile': 'Code',
    'Gemfile': 'Code',
    'Rakefile': 'Code',
}


class FileOrganizer:
    def __init__(self, folder_path):
        self.folder_path = Path(folder_path)
        self.log_file = self.folder_path / 'organization_log.json'
        self.moved_files = []
        self.errors = []
        self.skipped_files = []
        
    def get_category(self, file_path):
        """Determine the category for a file based on extension or special rules."""
        file_name = file_path.name
        extension = file_path.suffix.lower()
        
        # Check special files first (files without extensions)
        if file_name in SPECIAL_FILES:
            return SPECIAL_FILES[file_name]
        
        # Check by extension
        for category, extensions in FILE_CATEGORIES.items():
            if extension in extensions:
                return category
        
        return "Others"
    
    def should_exclude_file(self, file_path):
        """Check if file should be excluded from organization."""
        file_name = file_path.name
        
        # Skip hidden files and system files
        if file_name.startswith('.') and file_name in EXCLUDED_FILES:
            return True
        
        # Skip files that are already in category folders
        parent_name = file_path.parent.name
        if parent_name in FILE_CATEGORIES.keys() or parent_name == "Others":
            return True
            
        return False
    
    def get_unique_filename(self, target_path):
        """Generate a unique filename to avoid overwrites."""
        if not target_path.exists():
            return target_path
        
        stem = target_path.stem
        suffix = target_path.suffix
        parent = target_path.parent
        counter = 1
        
        while True:
            new_name = f"{stem}_{counter}{suffix}"
            new_path = parent / new_name
            if not new_path.exists():
                return new_path
            counter += 1
    
    def preview_organization(self):
        """Show what would be organized without actually moving files."""
        print("🔍 PREVIEW MODE - No files will be moved")
        print("=" * 50)
        
        preview_data = {}
        total_files = 0
        
        for file_path in self.folder_path.iterdir():
            if file_path.is_file() and not self.should_exclude_file(file_path):
                category = self.get_category(file_path)
                
                if category not in preview_data:
                    preview_data[category] = []
                
                preview_data[category].append(file_path.name)
                total_files += 1
        
        if total_files == 0:
            print("❌ No files found to organize.")
            return False
        
        print(f"📁 Found {total_files} files to organize:")
        print()
        
        for category, files in sorted(preview_data.items()):
            print(f"📂 {category}/ ({len(files)} files)")
            for file in sorted(files)[:5]:  # Show first 5 files
                print(f"    └── {file}")
            if len(files) > 5:
                print(f"    └── ... and {len(files) - 5} more files")
            print()
        
        return True
    
    def organize_files(self, dry_run=False):
        """Organize files into categories."""
        if dry_run:
            return self.preview_organization()
        
        print("🚀 Starting file organization...")
        print("=" * 40)
        
        total_files = 0
        processed_files = 0
        
        # First pass: count total files
        for file_path in self.folder_path.iterdir():
            if file_path.is_file() and not self.should_exclude_file(file_path):
                total_files += 1
        
        if total_files == 0:
            print("❌ No files found to organize.")
            return
        
        # Second pass: organize files
        for file_path in self.folder_path.iterdir():
            if not file_path.is_file():
                continue
            
            if self.should_exclude_file(file_path):
                self.skipped_files.append(str(file_path))
                continue
            
            try:
                category = self.get_category(file_path)
                category_folder = self.folder_path / category
                
                # Create category folder if it doesn't exist
                category_folder.mkdir(exist_ok=True)
                
                # Get unique filename to avoid overwrites
                target_path = self.get_unique_filename(category_folder / file_path.name)
                
                # Move the file
                shutil.move(str(file_path), str(target_path))
                
                # Log the move
                self.moved_files.append({
                    'original': str(file_path),
                    'new': str(target_path),
                    'category': category,
                    'timestamp': datetime.datetime.now().isoformat()
                })
                
                processed_files += 1
                
                # Show progress
                progress = (processed_files / total_files) * 100
                print(f"✅ [{progress:5.1f}%] Moved {file_path.name} → {category}/")
                
            except PermissionError:
                error_msg = f"Permission denied: {file_path.name}"
                self.errors.append(error_msg)
                print(f"⚠️  {error_msg}")
                
            except Exception as e:
                error_msg = f"Error moving {file_path.name}: {str(e)}"
                self.errors.append(error_msg)
                print(f"❌ {error_msg}")
        
        self.save_log()
        self.print_summary()
    
    def save_log(self):
        """Save organization log for potential undo."""
        log_data = {
            'timestamp': datetime.datetime.now().isoformat(),
            'moved_files': self.moved_files,
            'errors': self.errors,
            'skipped_files': self.skipped_files,
            'total_moved': len(self.moved_files),
            'total_errors': len(self.errors),
            'total_skipped': len(self.skipped_files)
        }
        
        try:
            with open(self.log_file, 'w') as f:
                json.dump(log_data, f, indent=2)
            print(f"📝 Log saved to: {self.log_file}")
        except Exception as e:
            print(f"⚠️  Could not save log: {e}")
    
    def print_summary(self):
        """Print organization summary."""
        print("\n" + "=" * 50)
        print("📊 ORGANIZATION SUMMARY")
        print("=" * 50)
        print(f"✅ Files moved: {len(self.moved_files)}")
        print(f"⚠️  Errors: {len(self.errors)}")
        print(f"⏭️  Skipped: {len(self.skipped_files)}")
        
        if self.moved_files:
            categories = {}
            for file_info in self.moved_files:
                category = file_info['category']
                categories[category] = categories.get(category, 0) + 1
            
            print("\n📁 Files organized by category:")
            for category, count in sorted(categories.items()):
                print(f"   {category}: {count} files")
        
        print("\n🎉 Organization complete!")
    
    def undo_organization(self):
        """Undo the last organization using the log file."""
        if not self.log_file.exists():
            print("❌ No organization log found. Cannot undo.")
            return
        
        try:
            with open(self.log_file, 'r') as f:
                log_data = json.load(f)
            
            moved_files = log_data.get('moved_files', [])
            if not moved_files:
                print("❌ No files to undo.")
                return
            
            print("🔄 Undoing organization...")
            success_count = 0
            
            for file_info in moved_files:
                try:
                    current_path = Path(file_info['new'])
                    original_path = Path(file_info['original'])
                    
                    if current_path.exists():
                        shutil.move(str(current_path), str(original_path))
                        success_count += 1
                        print(f"✅ Restored: {original_path.name}")
                    else:
                        print(f"⚠️  File not found: {current_path}")
                        
                except Exception as e:
                    print(f"❌ Error restoring {file_info['original']}: {e}")
            
            # Remove empty category folders
            for category in FILE_CATEGORIES.keys():
                category_folder = self.folder_path / category
                if category_folder.exists() and not any(category_folder.iterdir()):
                    category_folder.rmdir()
                    print(f"🗑️  Removed empty folder: {category}")
            
            # Remove Others folder if empty
            others_folder = self.folder_path / "Others"
            if others_folder.exists() and not any(others_folder.iterdir()):
                others_folder.rmdir()
                print(f"🗑️  Removed empty folder: Others")
            
            print(f"\n✅ Successfully restored {success_count} files")
            
            # Remove the log file
            self.log_file.unlink()
            print("📝 Organization log removed")
            
        except Exception as e:
            print(f"❌ Error reading log file: {e}")


def main():
    """Main function with improved user interface."""
    print("🗂️  ADVANCED FILE ORGANIZER")
    print("=" * 40)
    print("Organize your files into neat categories!")
    print()
    
    while True:
        print("Options:")
        print("1. Organize files")
        print("2. Preview organization (dry run)")
        print("3. Undo last organization")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '4':
            print("👋 Goodbye!")
            break
        
        if choice in ['1', '2', '3']:
            folder = input("\nEnter the path of the folder: ").strip()
            
            if not os.path.isdir(folder):
                print("❌ Invalid folder path.")
                continue
            
            organizer = FileOrganizer(folder)
            
            if choice == '1':
                organizer.organize_files(dry_run=False)
            elif choice == '2':
                organizer.organize_files(dry_run=True)
            elif choice == '3':
                organizer.undo_organization()
        else:
            print("❌ Invalid choice. Please enter 1, 2, 3, or 4.")
        
        print("\n" + "-" * 40)


if __name__ == "__main__":
    main()