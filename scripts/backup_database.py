#!/usr/bin/env python3
"""
Backup Database Script
Creates timestamped backup of the database
"""

import os
import sys
import shutil
import datetime
import glob

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../backend')))

from app.config import config


def create_backup():
    """Create a timestamped backup of the database"""
    
    print("💾 Creating Database Backup...")
    print("=" * 40)
    
    db_path = config.DATABASE_PATH
    backup_dir = os.path.join(os.path.dirname(db_path), 'backups')
    
    # Create backup directory if it doesn't exist
    if not os.path.exists(backup_dir):
        os.makedirs(backup_dir)
        print(f"📁 Created backup directory: {backup_dir}")
    
    # Check if database exists
    if not os.path.exists(db_path):
        print(f"❌ Database not found at: {db_path}")
        return False
    
    # Get database size
    db_size = os.path.getsize(db_path)
    db_size_mb = db_size / (1024 * 1024)
    
    # Create backup filename with timestamp
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_name = f"clinic_backup_{timestamp}.db"
    backup_path = os.path.join(backup_dir, backup_name)
    
    # Copy database file
    print(f"📋 Copying database ({db_size_mb:.2f} MB)...")
    shutil.copy2(db_path, backup_path)
    
    # Also backup WAL files if they exist
    wal_path = f"{db_path}-wal"
    shm_path = f"{db_path}-shm"
    
    if os.path.exists(wal_path):
        backup_wal = f"{backup_path}-wal"
        shutil.copy2(wal_path, backup_wal)
        
    if os.path.exists(shm_path):
        backup_shm = f"{backup_path}-shm"
        shutil.copy2(shm_path, backup_shm)
    
    # Update latest backup symlink
    latest_path = os.path.join(backup_dir, "clinic_backup_latest.db")
    if os.path.exists(latest_path):
        os.remove(latest_path)
    shutil.copy2(backup_path, latest_path)
    
    print(f"✅ Backup created: {backup_path}")
    print(f"📊 Backup size: {db_size_mb:.2f} MB")
    
    return True


def list_backups():
    """List all available backups"""
    
    db_path = config.DATABASE_PATH
    backup_dir = os.path.join(os.path.dirname(db_path), 'backups')
    
    if not os.path.exists(backup_dir):
        print("❌ No backups directory found")
        return []
    
    backups = glob.glob(os.path.join(backup_dir, "clinic_backup_*.db"))
    backups.sort(reverse=True)
    
    return backups


def restore_backup(backup_path=None):
    """Restore database from backup"""
    
    db_path = config.DATABASE_PATH
    
    if backup_path is None:
        backups = list_backups()
        if not backups:
            print("❌ No backups found")
            return False
        
        print("\n📋 Available backups:")
        for i, backup in enumerate(backups):
            size = os.path.getsize(backup) / (1024 * 1024)
            name = os.path.basename(backup)
            print(f"  {i+1}. {name} ({size:.2f} MB)")
        
        choice = input("\nSelect backup to restore (number): ")
        try:
            idx = int(choice) - 1
            backup_path = backups[idx]
        except (ValueError, IndexError):
            print("❌ Invalid choice")
            return False
    
    # Confirm restore
    print(f"\n⚠️  WARNING: This will overwrite your current database!")
    print(f"   Backup: {os.path.basename(backup_path)}")
    
    response = input("Are you sure? (yes/no): ")
    
    if response.lower() != 'yes':
        print("❌ Restore cancelled.")
        return False
    
    # Create backup of current database before restore
    print("💾 Creating backup of current database...")
    current_backup = f"{db_path}.before_restore"
    shutil.copy2(db_path, current_backup)
    
    # Restore from backup
    print(f"🔄 Restoring from backup...")
    shutil.copy2(backup_path, db_path)
    
    print(f"✅ Database restored from: {os.path.basename(backup_path)}")
    print(f"💾 Previous database saved as: {current_backup}")
    
    return True


def cleanup_old_backups(keep_count=10):
    """Delete old backups, keeping only the most recent ones"""
    
    backups = list_backups()
    
    if len(backups) <= keep_count:
        print(f"✅ Only {len(backups)} backups exist. No cleanup needed.")
        return
    
    to_delete = backups[keep_count:]
    
    print(f"🗑️  Cleaning up {len(to_delete)} old backups...")
    
    for backup in to_delete:
        os.remove(backup)
        print(f"  Deleted: {os.path.basename(backup)}")
    
    print(f"✅ Kept {keep_count} most recent backups")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Database Backup Tool')
    parser.add_argument('--backup', action='store_true', help='Create a backup')
    parser.add_argument('--list', action='store_true', help='List available backups')
    parser.add_argument('--restore', metavar='FILE', nargs='?', const='latest', help='Restore from backup')
    parser.add_argument('--cleanup', type=int, metavar='N', help='Keep only N recent backups')
    
    args = parser.parse_args()
    
    if args.backup:
        create_backup()
    elif args.list:
        backups = list_backups()
        print(f"\n📋 Found {len(backups)} backups:")
        for backup in backups:
            size = os.path.getsize(backup) / (1024 * 1024)
            print(f"  {os.path.basename(backup)} ({size:.2f} MB)")
    elif args.restore:
        if args.restore == 'latest':
            backups = list_backups()
            if backups:
                restore_backup(backups[0])
            else:
                print("❌ No backups found")
        else:
            restore_backup(args.restore)
    elif args.cleanup:
        cleanup_old_backups(args.cleanup)
    else:
        # Default action: create backup
        create_backup()