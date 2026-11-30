import pytest

from question_deck import QuestionDeck


def test_draws_questions_in_order_for_each_category():
    deck = QuestionDeck()

    assert deck.draw("Pop") == "Pop Question 0"
    assert deck.draw("Pop") == "Pop Question 1"
    assert deck.draw("Rock") == "Rock Question 0"


@pytest.mark.parametrize("category", QuestionDeck.CATEGORIES)
def test_every_category_starts_with_50_questions(category):
    assert QuestionDeck().remaining(category) == 50


def test_drawing_removes_question_only_from_that_category():
    deck = QuestionDeck()

    deck.draw("Science")

    assert deck.remaining("Science") == 49
    assert deck.remaining("Pop") == 50


def test_questions_per_category_is_configurable():
    deck = QuestionDeck(questions_per_category=2)

    deck.draw("Sports")
    deck.draw("Sports")

    with pytest.raises(IndexError):
        deck.draw("Sports")


def test_unknown_category_raises_key_error():
    with pytest.raises(KeyError):
        QuestionDeck().draw("History")
