import hashlib
import random
import string
import sys

def generate_random_hash():
    """Generate a random 32-character hash using SHA-256"""
    # Create random input data
    random_data = ''.join(random.choices(string.ascii_letters + string.digits, k=50))
    # Generate SHA-256 hash and take first 32 characters
    hash_object = hashlib.sha256(random_data.encode())
    return hash_object.hexdigest()[:32]

def find_double_zero_hash(max_attempts=1000):
    """
    Generate random hashes until finding one that starts with '00'
    
    Args:
        max_attempts (int): Maximum number of attempts before giving up
        
    Returns:
        tuple: (success: bool, hash: str, attempts: int)
    """
    print(f"Searching for a hash starting with '00'...")
    print(f"Maximum attempts: {max_attempts}")
    print("-" * 50)
    
    for attempt in range(1, max_attempts + 1):
        current_hash = generate_random_hash()
        
        # Print progress every 100 attempts
        if attempt % 100 == 0:
            print(f"Attempt {attempt}: {current_hash}")
        
        # Check if hash starts with '00'
        if current_hash.startswith('00'):
            print(f"\n🎉 SUCCESS! Found hash starting with '00'")
            print(f"Hash: {current_hash}")
            print(f"Found after {attempt} attempts")
            return True, current_hash, attempt
    
    print(f"\n❌ FAILED: No hash found after {max_attempts} attempts")
    return False, None, max_attempts

def main():
    """Main function to run the hash finding process"""
    try:
        success, found_hash, attempts = find_double_zero_hash(1000)
        
        if success:
            print(f"\nTest PASSED: Hash '{found_hash}' starts with '00'")
            return 0  # Success exit code
        else:
            print(f"\nTest FAILED: No suitable hash found in {attempts} attempts")
            return 1  # Failure exit code
            
    except Exception as e:
        print(f"Error occurred: {e}")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)