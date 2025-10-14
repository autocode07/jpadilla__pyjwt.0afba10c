import base64


def base64url_decode(input):
    """TODO: Implement this function"""
    # Add padding back to make length multiple of 4
    padding = b'=' * (4 - len(input) % 4) % 4
    return base64.urlsafe_b64decode(input + padding)


def base64url_encode(input):
    return base64.urlsafe_b64encode(input).replace(b'=', b'')
