import unittest
from unittest.mock import patch, MagicMock
from app.services.book_service import BookService

class TestBookService(unittest.TestCase):
    @patch('app.services.book_service.get_db_connection')
    def test_get_all_books(self, mock_get_conn):
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_get_conn.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor
        
        mock_cursor.description = (('id',), ('title',), ('author',), ('isbn',), ('quantity',), ('available_quantity',))
        mock_cursor.fetchall.return_value = [
            (1, 'Book 1', 'Author 1', 'ISBN1', 5, 5),
            (2, 'Book 2', 'Author 2', 'ISBN2', 3, 2)
        ]
        
        books = BookService.get_all_books()
        
        self.assertEqual(len(books), 2)
        self.assertEqual(books[0].title, 'Book 1')
        self.assertEqual(books[1].available_quantity, 2)

    @patch('app.services.book_service.get_db_connection')
    def test_add_book(self, mock_get_conn):
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_get_conn.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor
        
        success, msg = BookService.add_book('New Book', 'New Author', '12345', 10)
        
        self.assertTrue(success)
        mock_cursor.execute.assert_called_once()
        mock_conn.commit.assert_called_once()
