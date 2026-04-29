import logging

logger = logging.getLogger(__name__)


# Replacing default django logging with custom just for preference with how the messages look.
class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # This part runs before view resolution
        return self.get_response(request)

    def process_view(self, request, view_func, view_args, view_kwargs):
        method = request.method
        path = request.get_full_path()

        pk = view_kwargs.get('pk', None)

        logmessage = f"Request: {method} {path} "

        if pk is not None:
            logmessage += f"| pk: {pk}"

        logger.info(logmessage)
        return None

    def process_exception(self, request, exception):
        logger.error(
            f"Exception occurred during request to {request.path}: {str(exception)}",
            exc_info=True
        )
        return None