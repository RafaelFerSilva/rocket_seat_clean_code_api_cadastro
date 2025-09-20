from src.controllers.interfaces.user_creator import UserCreatorInterface
from src.errors.error_handler import handle_error
from src.validators.user_creator_validator import user_creator_validator
from .http_types.http_request import HttpRequest
from .http_types.http_response import HttpResponse

class UserCreatorView:
    def __init__(self, user_creator: UserCreatorInterface):
        self.__user_creator = user_creator

    def handle_insert_new_user(self, req: HttpRequest) -> HttpResponse:
        try:
            user_creator_validator(req)
            
            person_name = req.body["person_name"]
            age = req.body["age"]
            height = req.body["height"]

            response = self.__user_creator.insert_new_user(person_name, age, height)
            return HttpResponse(
                status_code=201,
                body=response
            )
        except Exception as e:
            return handle_error(e)
