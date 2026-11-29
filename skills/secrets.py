"""Linux encrypted preferences, with the encryption key in Secret Service."""
import threading

PREFIX = 'secretservice:v1:'
LOCK = threading.Lock()


def protect_linux(value, decrypt=False):
    from cryptography.fernet import Fernet, InvalidToken
    try:
        # Select the OS service explicitly: never fall back to a plaintext backend.
        from keyring.backends.SecretService import Keyring
        backend = Keyring()
        if decrypt and not value.startswith(PREFIX):
            raise ValueError('This credential belongs to another OS. Connect the provider again on Linux.')
        with LOCK:
            key = backend.get_password('CyAICodex', 'preferences-encryption-key-v1')
            if not key and not decrypt:
                key = Fernet.generate_key().decode('ascii')
                backend.set_password('CyAICodex', 'preferences-encryption-key-v1', key)
            if not key:
                raise ValueError('The session keyring no longer contains this key. Connect the provider again.')
        cipher = Fernet(key.encode('ascii'))
        if decrypt:
            return cipher.decrypt(value[len(PREFIX):].encode('ascii')).decode('utf-8')
        return PREFIX + cipher.encrypt(value.encode('utf-8')).decode('ascii')
    except InvalidToken:
        raise ValueError('The session keyring could not decrypt this credential. Connect the provider again.') from None
    except ValueError:
        raise
    except Exception:
        raise ValueError('Unlock the Linux session keyring (Secret Service), or use the provider environment variable.') from None
