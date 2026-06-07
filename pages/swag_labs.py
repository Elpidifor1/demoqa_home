from selenium.common.exceptions import NoSuchElementException

#класс наследуется от класса BasePage (при импорте указывается его путь вместе с каталогом)
from pages.base_page import BasePage

#создаем класс конкретной страницы
class SwagLabs(BasePage):
    #класс пока не имеет атрибутов, конструктор не требуется
#создаем метод exist_icon: он вызывает метод find_elements родительского класса и передает в него наш локатор locator='#app > header > a'
    def exist_icon(self,locator):
        try:
            self.find_element(locator=locator)
        except NoSuchElementException:
            return False
        return True