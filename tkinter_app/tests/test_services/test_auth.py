import unittest
from unittest.mock import patch, MagicMock
from app.services.auth import login_user

class TestAuth(unittest.TestCase):
    @patch('app.services.auth.get_db_connection')
    def test_login_success(self, mock_get_conn):
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_get_conn.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor
        
        mock_cursor.description = (('id',), ('username',), ('role',))
        mock_cursor.fetchone.return_value = (1, 'admin', 'admin')
        
        user = login_user('admin', 'admin123')
        
        self.assertIsNotNone(user)
        self.assertEqual(user.username, 'admin')
        self.assertEqual(user.role, 'admin')

    @patch('app.services.auth.get_db_connection')
    def test_login_failure(self, mock_get_conn):
        mock_conn = MagicMock()
        mock_cursor = MagicMock()
        mock_get_conn.return_value = mock_conn
        mock_conn.cursor.return_value = mock_cursor
        
        mock_cursor.description = (('id',), ('username',), ('role',))
        mock_cursor.fetchone.return_value = None
        
        user = login_user('admin', 'wrongpass')
        self.assertIsNone(user)
