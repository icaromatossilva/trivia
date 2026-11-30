from collections import deque


class QuestionDeck:
    """Baralho de perguntas do Trivia, com uma fila por categoria.

    Cada pergunta sai do baralho ao ser sorteada (draw) e nao volta mais.
    """

    CATEGORIES = ('Pop', 'Science', 'Sports', 'Rock')

    def __init__(self, questions_per_category=50):
        self._questions = {
            category: deque(
                "%s Question %s" % (category, index)
                for index in range(questions_per_category)
            )
            for category in self.CATEGORIES
        }

    def draw(self, category):
        """Retira e devolve a proxima pergunta da categoria.

        Levanta KeyError se a categoria nao existe e IndexError se
        as perguntas dela acabaram.
        """
        return self._questions[category].popleft()

    def remaining(self, category):
        """Quantas perguntas ainda restam na categoria."""
        return len(self._questions[category])
