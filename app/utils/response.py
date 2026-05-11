from flask import jsonify


def layui_table_response(data, count=None):
    """Standard Layui table JSON response matching original ResponseInfo format."""
    return jsonify({
        'code': 0,
        'msg': 'success',
        'count': count if count is not None else len(data),
        'data': data
    })


def layui_error_response(msg='error', code=1, http_status=403):
    """Standard Layui error response."""
    return jsonify({
        'code': code,
        'msg': msg,
        'count': 0,
        'data': []
    }), http_status


def layui_success_response(msg='success'):
    """Simple success response for write operations."""
    return jsonify({'code': 0, 'msg': msg})
