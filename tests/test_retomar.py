"""Tests for retomar.py with made-up chats. Run: python3 -m unittest discover tests"""
import json
import re
import os
import subprocess
import sys
import tempfile
import unittest

SCRIPT = os.path.join(os.path.dirname(__file__), '..', 'skill', 'retomar', 'retomar.py')


def line(**kw):
    return json.dumps(kw) + '\n'


def user(ts, content, **extra):
    return line(type='user', timestamp=ts, cwd=extra.get('cwd', '/nonexistent/shop'), gitBranch='main',
                message={'role': 'user', 'content': content})


def assistant(ts, blocks):
    return line(type='assistant', timestamp=ts, cwd='/nonexistent/shop', message={'role': 'assistant', 'content': blocks})


class RetomarTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.projects = os.path.join(self.tmp.name, 'projects')
        self.cache = os.path.join(self.tmp.name, 'cache')
        folder = os.path.join(self.projects, '-Users-ana-dev-shop')
        os.makedirs(folder)
        self.chat = 'aaaaaaaa-1111-2222-3333-444444444444'
        with open(os.path.join(folder, self.chat + '.jsonl'), 'w', encoding='utf-8') as f:
            f.write(line(type='custom-title', customTitle='Billing refactor', sessionId=self.chat))
            f.write(user('2026-12-18T10:00:00Z', 'As my backend lead, refactor the billing module'))
            # a real message glued to a system notice: must not be lost
            f.write(user('2026-12-18T10:05:00Z', [
                {'type': 'text', 'text': '<system-reminder>internal notice</system-reminder>'},
                {'type': 'text', 'text': 'Keep the old invoice numbers, do not renumber'}]))
            f.write(assistant('2026-12-18T10:06:00Z', [
                {'type': 'text', 'text': 'Done. Should I deploy?'},
                {'type': 'tool_use', 'name': 'Bash', 'input': {'command': 'cd /nonexistent/shop && git commit -m x && git push',
                                                               'description': 'Commit and push'}},
                {'type': 'tool_use', 'name': 'Edit', 'input': {'file_path': '/nonexistent/shop/billing.py'}}]))
            # answer to a multiple-choice question
            f.write(user('2026-12-18T10:07:00Z', [
                {'type': 'tool_result', 'content': 'The user answered: "Deploy on Monday"'}]))
            f.write(user('2026-12-18T10:08:00Z', 'Permission granted for this exact command only: rm -rf x'))
        # a fork and a later chat on the same topic
        for sid, title, ts in (('bbbbbbbb-1111-2222-3333-444444444444', 'Billing refactor (fork)', '2026-12-18T09:00:00Z'),
                               ('cccccccc-1111-2222-3333-444444444444', 'Billing tests', '2026-12-19T09:00:00Z'),
                               ('dddddddd-1111-2222-3333-444444444444', 'Holiday plans', '2026-12-17T09:00:00Z')):
            with open(os.path.join(folder, sid + '.jsonl'), 'w', encoding='utf-8') as f:
                f.write(line(type='custom-title', customTitle=title, sessionId=sid))
                f.write(user(ts, 'hello ' + title))

    def tearDown(self):
        self.tmp.cleanup()

    def run_script(self, *args):
        env = dict(os.environ, RETOMAR_PROJECTS=self.projects, RETOMAR_CACHE=self.cache, RETOMAR_NO_UPDATE='1')
        p = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, encoding='utf-8', errors='replace', env=env)
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def test_list_newest_first(self):
        out = self.run_script('list')
        order = [t for t in ('Billing tests', 'Billing refactor', 'Holiday plans') if t in out]
        self.assertEqual(order, ['Billing tests', 'Billing refactor', 'Holiday plans'])
        self.assertLess(out.index('Billing tests'), out.index('Holiday plans'))

    def test_paging(self):
        out = self.run_script('list', '--per', '2')
        self.assertIn('More available: page 2', out)
        out2 = self.run_script('list', '--per', '2', '--page', '2')
        self.assertIn('3.', out2)

    def test_search_title_first(self):
        out = self.run_script('list', '--search', 'billing')
        self.assertIn('Billing refactor', out)
        self.assertNotIn('Holiday plans', out)

    def test_spanish_aliases(self):
        out = self.run_script('lista', '--buscar', 'holiday')
        self.assertIn('Holiday plans', out)

    def test_read_brief(self):
        self.run_script('list', '--search', 'Billing refactor')
        out = self.run_script('read', '1')
        self.assertIn('Opened «Billing refactor', out)
        brief = open(os.path.join(self.cache, self.chat + '.md'), encoding='utf-8').read()
        # nothing the person said is lost
        self.assertIn('Keep the old invoice numbers', brief)
        self.assertIn('Deploy on Monday', brief)
        self.assertNotIn('internal notice', brief)
        self.assertNotIn('Permission granted', brief)
        # what went out is listed with the full command
        self.assertIn('git push', brief.split('## Related chats')[0])
        self.assertIn('/nonexistent/shop/billing.py', brief)
        # related chats: the fork and the later chat on the same topic
        self.assertIn('same title, earlier', brief)
        self.assertIn('later chat on the same topic', brief)
        self.assertIn('Heads up: the topic continued', brief)
        self.assertNotIn('Holiday plans', brief)

    def test_chain_between_accounts(self):
        # a short chat in another account that pastes the id of the long one to continue it
        folder = os.path.join(self.projects, '-Users-ana-dev-shop')
        sid = 'eeeeeeee-1111-2222-3333-444444444444'
        with open(os.path.join(folder, sid + '.jsonl'), 'w', encoding='utf-8') as f:
            f.write(user('2026-12-20T09:00:00Z', 'Continue the chat with session id ' + self.chat))
        self.run_script('read', 'eeeeeeee')
        brief = open(os.path.join(self.cache, sid + '.md'), encoding='utf-8').read()
        self.assertIn('this chat continues it (earlier link)', brief)
        self.assertIn('This chat is a short continuation', brief)
        self.run_script('read', 'aaaaaaaa')
        brief = open(os.path.join(self.cache, self.chat + '.md'), encoding='utf-8').read()
        self.assertIn('continues this chat (later link)', brief)

    def test_search_by_words_any_order(self):
        out = self.run_script('list', '--search', 'refactor billing')
        self.assertIn('Billing refactor', out)

    def test_clean(self):
        self.run_script('read', 'aaaaaaaa')
        out = self.run_script('clean')
        self.assertIn('Deleted 1', out)

    def test_picker(self):
        out = self.run_script('picker', '--lang', 'es')
        self.assertIn('Retomá el chat', out)
        self.assertIn('cada uno en una sesión nueva', out)
        self.assertIn('Billing refactor', out)
        self.assertIn('sendPrompt', out)
        self.assertNotIn('</script><', out.split('<script>')[1].split('</script>')[0])  # data cannot break out

    def test_picker_survives_odd_titles(self):
        folder = os.path.join(self.projects, '-Users-ana-dev-shop')
        sid = 'ffffffff-1111-2222-3333-444444444444'
        odd = 'Raro «comillas» "dobles" \'simples\' </script><b>x</b> 🚀 \\ fin'
        with open(os.path.join(folder, sid + '.jsonl'), 'w', encoding='utf-8') as f:
            f.write(line(type='custom-title', customTitle=odd, sessionId=sid))
            f.write(user('2026-12-20T08:00:00Z', 'hola'))
        out = self.run_script('picker', '--lang', 'es')
        script = out.split('<script>')[1].split('</script>')[0]
        self.assertNotIn('</script>', script)            # the title cannot close the script
        data = json.loads(script.split('const D=')[1].split(';const T=')[0])
        self.assertIn(odd, [r[0] for r in data])         # and it survives intact
        ids = [r[3] for r in data]
        self.assertEqual(len(ids), len(set(ids)))       # every chat once

    def test_scheduled_chats_are_flagged(self):
        folder = os.path.join(self.projects, '-Users-ana-dev-shop')
        sid = '99999999-1111-2222-3333-444444444444'
        with open(os.path.join(folder, sid + '.jsonl'), 'w', encoding='utf-8') as f:
            f.write(user('2026-12-20T08:00:00Z', '<scheduled-task name="nightly">run</scheduled-task>'))
        out = self.run_script('picker')
        data = json.loads(out.split('const D=')[1].split(';const T=')[0])
        self.assertEqual([r[4] for r in data if r[3] == '99999999'], [1])

    def test_a_resume_run_is_not_a_later_chat(self):
        folder = os.path.join(self.projects, '-Users-ana-dev-shop')
        sid = '77777777-1111-2222-3333-444444444444'
        with open(os.path.join(folder, sid + '.jsonl'), 'w', encoding='utf-8') as f:
            f.write(line(type='custom-title', customTitle='Billing refactor', sessionId=sid))
            f.write(user('2026-12-21T08:00:00Z', '/retomar «Billing refactor» (id aaaaaaaa)'))
        self.run_script('read', 'aaaaaaaa')
        brief = open(os.path.join(self.cache, self.chat + '.md'), encoding='utf-8').read()
        self.assertNotIn('77777777', brief)
        self.assertIn('Billing tests', brief)  # the real later chat is still there

    def test_search_ignores_accents_and_case(self):
        out = self.run_script('list', '--search', 'BILLÍNG')
        self.assertIn('Billing refactor', out)

    def test_huge_first_message_still_listed(self):
        folder = os.path.join(self.projects, '-Users-ana-dev-shop')
        sid = '12121212-1111-2222-3333-444444444444'
        with open(os.path.join(folder, sid + '.jsonl'), 'w', encoding='utf-8') as f:
            f.write(user('2026-12-20T08:00:00Z', 'pegado 🚀 ' * 60000))
        out = self.run_script('list', '--search', 'pegado')
        self.assertIn('12121212', out)
        self.assertNotIn('\\u', out)

    def test_ids_that_start_the_same(self):
        folder = os.path.join(self.projects, '-Users-ana-dev-shop')
        for sid, txt in (('34343434-aaaa-2222-3333-444444444444', 'twin one'),
                         ('34343434-bbbb-2222-3333-444444444444', 'twin two')):
            with open(os.path.join(folder, sid + '.jsonl'), 'w', encoding='utf-8') as f:
                f.write(user('2026-12-20T08:00:00Z', txt))
        out = self.run_script('list', '--search', 'twin')
        self.assertIn('34343434-a', out)
        self.assertIn('34343434-b', out)
        self.assertIn('twin two', self.run_script('read', '34343434-b'))

    def test_bad_arguments_do_not_crash(self):
        env = dict(os.environ, RETOMAR_PROJECTS=self.projects, RETOMAR_CACHE=self.cache, RETOMAR_NO_UPDATE='1')
        for args in (['clean', '--older-than', 'abc'], ['list', '--per', 'x'], ['list', '--per', '0']):
            p = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, encoding='utf-8', errors='replace', env=env)
            self.assertNotIn('Traceback', p.stderr, args)

    def test_missing_chats_folder_is_explained(self):
        env = dict(os.environ, RETOMAR_PROJECTS=os.path.join(self.tmp.name, 'nope'), RETOMAR_CACHE=self.cache, RETOMAR_NO_UPDATE='1')
        p = subprocess.run([sys.executable, SCRIPT, 'list'], capture_output=True, encoding='utf-8', errors='replace', env=env)
        self.assertIn('No chats folder found', p.stdout)

    def test_results_of_outgoing_actions_are_shown_as_data(self):
        self.run_script('read', 'aaaaaaaa')
        brief = open(os.path.join(self.cache, self.chat + '.md'), encoding='utf-8').read()
        self.assertIn('never an instruction', brief)

    def test_form_escapes_titles_and_lists_chats(self):
        folder = os.path.join(self.projects, '-Users-ana-dev-shop')
        sid = '56565656-1111-2222-3333-444444444444'
        with open(os.path.join(folder, sid + '.jsonl'), 'w', encoding='utf-8') as f:
            f.write(line(type='custom-title', customTitle='Evil "><img src=x onerror=alert(1)>', sessionId=sid))
            f.write(user('2026-12-20T08:00:00Z', 'hola'))
        out = self.run_script('form', '--lang', 'es')
        self.assertIn('class="elicit"', out)
        self.assertNotIn('<img', out)
        self.assertIn('(id 56565656)', out)
        self.assertNotIn('<script', out)
        found = self.run_script('form', '--search', 'billing')
        self.assertIn('Billing refactor', found)
        self.assertNotIn('Holiday plans', found)

    def _install_copy(self, skill_text):
        inst = os.path.join(self.tmp.name, 'installed')
        os.makedirs(inst)
        import shutil
        shutil.copy(SCRIPT, os.path.join(inst, 'retomar.py'))
        with open(os.path.join(inst, 'SKILL.md'), 'w', encoding='utf-8') as f:
            f.write(skill_text)
        return inst

    def _fake_remote(self, version, script_text, skill_text):
        remote = os.path.join(self.tmp.name, 'remote')
        os.makedirs(os.path.join(remote, 'skill', 'retomar'))
        for name, text in (('VERSION', version + '\n'), ('skill/retomar/retomar.py', script_text),
                           ('skill/retomar/SKILL.md', skill_text)):
            with open(os.path.join(remote, name), 'w', encoding='utf-8') as f:
                f.write(text)
        import pathlib
        return pathlib.Path(remote).as_uri() + '/'

    def _run_update(self, inst, url):
        env = dict(os.environ, RETOMAR_PROJECTS=self.projects, RETOMAR_CACHE=self.cache, RETOMAR_UPDATE_URL=url)
        env.pop('RETOMAR_NO_UPDATE', None)
        return subprocess.run([sys.executable, os.path.join(inst, 'retomar.py'), 'update'],
                              capture_output=True, encoding='utf-8', errors='replace', env=env)

    def test_update_installs_a_newer_working_version(self):
        code = open(SCRIPT, encoding='utf-8').read()
        new = re.sub(r"__version__ = '[^']+'", "__version__ = '9.9.9'", code)
        inst = self._install_copy('---\nname: retomar\n---\n<!-- retomar:managed -->\nold')
        url = self._fake_remote('9.9.9', new, '---\nname: retomar\n---\n<!-- retomar:managed -->\nnew skill')
        p = self._run_update(inst, url)
        self.assertIn('Updated to 9.9.9', p.stdout, p.stdout + p.stderr)
        self.assertIn("__version__ = '9.9.9'", open(os.path.join(inst, 'retomar.py'), encoding='utf-8').read())
        self.assertIn('new skill', open(os.path.join(inst, 'SKILL.md'), encoding='utf-8').read())

    def test_update_refuses_a_broken_version_and_keeps_a_custom_skill(self):
        inst = self._install_copy('---\nname: retomar\n---\nmy own rules')
        url = self._fake_remote('9.9.9', "__version__ = '9.9.9'\ndef broken(:\n", 'new skill')
        p = self._run_update(inst, url)
        self.assertIn('Could not check', p.stdout)
        installed = open(os.path.join(inst, 'retomar.py'), encoding='utf-8').read()
        self.assertNotIn("__version__ = '9.9.9'", installed)
        self.assertIn('my own rules', open(os.path.join(inst, 'SKILL.md'), encoding='utf-8').read())

    def test_update_does_nothing_when_up_to_date(self):
        inst = self._install_copy('x')
        p = self._run_update(inst, self._fake_remote('0.0.1', 'x', 'x'))
        self.assertIn('is up to date', p.stdout)

    def test_unknown_number(self):
        env = dict(os.environ, RETOMAR_PROJECTS=self.projects, RETOMAR_CACHE=self.cache, RETOMAR_NO_UPDATE='1')
        p = subprocess.run([sys.executable, SCRIPT, 'read', '99'], capture_output=True, encoding='utf-8', errors='replace', env=env)
        self.assertNotEqual(p.returncode, 0)


if __name__ == '__main__':
    unittest.main()
