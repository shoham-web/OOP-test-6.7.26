from abc import abstractmethod, ABC


class Gift(ABC):

    @abstractmethod
    def open_gift(self):
        pass