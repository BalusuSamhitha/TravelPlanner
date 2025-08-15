# backend/utils/errors.py

from flask import jsonify

ERROR_MESSAGES = {
    'not_found': 'Resource not found',
    'invalid_request': 'Invalid request',
    'server_error': 'Internal server error',
    'unauthorized': 'Unauthorized access',
    'token_expired': 'Token expired',
    'invalid_token': 'Invalid token',
    'not_trip_member': 'User is not a member of this trip',
    'generic_error': 'Something went wrong',
}

def error_response(key, status_code=400, extra=None):
    """Utility to return a consistent error response."""
    message = ERROR_MESSAGES.get(key, ERROR_MESSAGES['generic_error'])
    response = {'error': message}
    if extra:
        response.update(extra)
    return jsonify(response), status_code
