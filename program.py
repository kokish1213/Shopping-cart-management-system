import sys

# Linked List
class ItemNode:
    def __init__(self, item_id, count):
        self.item_id = item_id
        self.count = count
        self.next = None

class UserNode:
    def __init__(self, user_id):
        self.user_id = user_id
        self.items = None
        self.next = None

# ver 1
# 建立 user array（ 5000 users）
users = [None] * 5000

# function
def add_item_v1(user_id, item_id, count):
    head = users[user_id]

    if head is None:
        users[user_id] = ItemNode(item_id, count)
        return

    # 如果第一個節點就是要加的項目
    if head.item_id == item_id:
        head.count += count
        return

    # 若需插到最前面
    if item_id < head.item_id:
        new_node = ItemNode(item_id, count)
        new_node.next = head
        users[user_id] = new_node
        return

    # 找插入位置
    curr = head
    while curr.next and curr.next.item_id < item_id:
        curr = curr.next

    # 如果 item 已存在
    if curr.next and curr.next.item_id == item_id:
        curr.next.count += count
        return

    # 插入新節點
    new_node = ItemNode(item_id, count)
    new_node.next = curr.next
    curr.next = new_node


def remove_item_v1(user_id, item_id, count):
    head = users[user_id]
    if head is None:
        return

    # 第一個節點就是要刪的項目
    if head.item_id == item_id:
        if head.count > count:
            head.count -= count
        else:
            users[user_id] = head.next  # 移除節點
        return

    prev = head
    curr = head.next

    # 找位置
    while curr and curr.item_id < item_id:
        prev = curr
        curr = curr.next

    # 找到目標項目
    if curr and curr.item_id == item_id:
        if curr.count > count:
            curr.count -= count
        else:
            prev.next = curr.next  # 刪除節點
        return

    return

def print_cart_v1(user_id):
    curr = users[user_id]
    items = []
    while curr:
        if curr.count > 0:
            items.append(str(curr.item_id))
        curr = curr.next
    print(" ".join(items))


def calc_similarity_v1(user_id1, user_id2):
    if not (0 <= user_id1 < len(users)) or not (0 <= user_id2 < len(users)):
        return 0

    head1 = users[user_id1]
    head2 = users[user_id2]
    dot = 0
    sum1 = 0
    sum2 = 0

    # 按照公式
    while head1 and head2:
        if head1.item_id == head2.item_id:
            dot += head1.count * head2.count
            sum1 += head1.count
            sum2 += head2.count
            head1 = head1.next
            head2 = head2.next
        elif head1.item_id < head2.item_id:
            sum1 += head1.count
            head1 = head1.next
        else:
            sum2 += head2.count
            head2 = head2.next

    while head1:
        sum1 += head1.count
        head1 = head1.next
    while head2:
        sum2 += head2.count
        head2 = head2.next

    if sum1 == 0 or sum2 == 0:
        return 0

    return dot / (sum1 * sum2)


def similarity_v1(user_id1, user_id2, user_id3):
    sim12 = calc_similarity_v1(user_id1, user_id2)
    sim13 = calc_similarity_v1(user_id1, user_id3)
    if sim12 > sim13:
        print(user_id2)
    elif sim12 < sim13:
        print(user_id3)
    else:
        print('They are the same.')

# ver 2
head_v2 = None

# function
def add_item_v2(user_id, item_id, count):
    global head_v2

    # 找使用者 (插入 UserNode)
    prev_user = None
    curr_user = head_v2

    # 找到該 user 或應該插入的位置
    while curr_user and curr_user.user_id < user_id:
        prev_user = curr_user
        curr_user = curr_user.next

    # 如果沒找到就建立新使用者
    if curr_user is None or curr_user.user_id != user_id:
        new_user = UserNode(user_id)
        new_user.next = curr_user
        if prev_user:
            prev_user.next = new_user
        else:
            head_v2 = new_user
        curr_user = new_user

    # 操作該使用者的購物車 (items)
    head_item = curr_user.items

    # 如果購物車是空的
    if head_item is None:
        curr_user.items = ItemNode(item_id, count)
        return

    # 如果第一個 item 就是目標
    if head_item.item_id == item_id:
        head_item.count += count
        return

    # 若需要插在最前面
    if item_id < head_item.item_id:
        new_item = ItemNode(item_id, count)
        new_item.next = head_item
        curr_user.items = new_item
        return

    # 找插入位置
    curr_item = head_item
    while curr_item.next and curr_item.next.item_id < item_id:
        curr_item = curr_item.next

    # 如果 item 已存在
    if curr_item.next and curr_item.next.item_id == item_id:
        curr_item.next.count += count
        return

    # 插入新節點
    new_item = ItemNode(item_id, count)
    new_item.next = curr_item.next
    curr_item.next = new_item

def remove_item_v2(user_id, item_id, count):
    global head_v2

    # 找使用者
    prev_user = None
    curr_user = head_v2

    while curr_user and curr_user.user_id < user_id:
        prev_user = curr_user
        curr_user = curr_user.next

    # 找不到該使用者
    if curr_user is None or curr_user.user_id != user_id:
        return

    # 找 item（購物車層）
    head_item = curr_user.items
    if head_item is None:
        return

    # 如果第一個 item 就是要刪除的
    if head_item.item_id == item_id:
        if head_item.count > count:
            head_item.count -= count
        else:
            curr_user.items = head_item.next  # 移除節點
        return

    # 往後找 item
    prev_item = head_item
    curr_item = head_item.next

    while curr_item and curr_item.item_id < item_id:
        prev_item = curr_item
        curr_item = curr_item.next

    # 找到目標 item
    if curr_item and curr_item.item_id == item_id:
        if curr_item.count > count:
            curr_item.count -= count
        else:
            prev_item.next = curr_item.next  # 刪除節點
    return

def print_cart_v2(user_id):
    global head_v2

    # 找使用者
    curr_user = head_v2
    while curr_user and curr_user.user_id < user_id:
        curr_user = curr_user.next

    # 使用者不存在
    if curr_user is None or curr_user.user_id != user_id:
        print()  # 印空行（表示該使用者購物車為空）
        return

    # 走訪購物車 linked list
    curr_item = curr_user.items
    items = []

    while curr_item:
        if curr_item.count > 0:
            items.append(str(curr_item.item_id))
        curr_item = curr_item.next

    # 輸出購物車內容
    print(" ".join(items))

def calc_similarity_v2(user_id1, user_id2):
    # 找使用者
    curr_user1 = head_v2
    curr_user2 = head_v2
    while curr_user1 and curr_user1.user_id < user_id1:
        curr_user1 = curr_user1.next
    if curr_user1 is None or curr_user1.user_id != user_id1:
        return 0

    while curr_user2 and curr_user2.user_id < user_id2:
        curr_user2 = curr_user2.next
    if curr_user2 is None or curr_user2.user_id != user_id2:
        return 0

    curr_item1 = curr_user1.items
    curr_item2 = curr_user2.items
    dot = 0
    sum1 = 0
    sum2 = 0
    while curr_item1 and curr_item2:
        if curr_item1.item_id == curr_item2.item_id:
            dot += curr_item1.count * curr_item2.count
            sum1 += curr_item1.count
            sum2 += curr_item2.count
            curr_item1 = curr_item1.next
            curr_item2 = curr_item2.next
        elif curr_item1.item_id < curr_item2.item_id:
            sum1 += curr_item1.count
            curr_item1 = curr_item1.next
        else:
            sum2 += curr_item2.count
            curr_item2 = curr_item2.next

    # 加入剩下的節點
    while curr_item1:
        sum1 += curr_item1.count
        curr_item1 = curr_item1.next
    while curr_item2:
        sum2 += curr_item2.count
        curr_item2 = curr_item2.next

    if sum1 == 0 or sum2 == 0:
        return 0

    return dot / (sum1 * sum2)

def similarity_v2(user_id1, user_id2, user_id3):
    sim12 = calc_similarity_v2(user_id1, user_id2)
    sim13 = calc_similarity_v2(user_id1, user_id3)
    if sim12 > sim13:
        print(user_id2)
    elif sim12 < sim13:
        print(user_id3)
    else:
        print('They are the same.')

# 主程式
if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("用法: python3 program.py <版本> <輸入檔案>")
        sys.exit(1)

    version = sys.argv[1]
    input_file = sys.argv[2]

    if version == "1":
        # 這裡處理 input.txt，模擬執行 ver1
        with open(input_file, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()
                if not parts:
                    continue

                cmd = parts[0]
                if cmd == "a":
                    add_item_v1(int(parts[1]), int(parts[2]), int(parts[3]))
                elif cmd == "r":
                    remove_item_v1(int(parts[1]), int(parts[2]), int(parts[3]))
                elif cmd == "p":
                    print_cart_v1(int(parts[1]))
                elif cmd == "s":
                    similarity_v1(int(parts[1]), int(parts[2]), int(parts[3]))
    elif version == "2":
        # 這裡處理 input.txt，模擬執行 ver2
        with open(input_file, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split()
                if not parts:
                    continue

                cmd = parts[0]
                if cmd == "a":
                    add_item_v2(int(parts[1]), int(parts[2]), int(parts[3]))
                elif cmd == "r":
                    remove_item_v2(int(parts[1]), int(parts[2]), int(parts[3]))
                elif cmd == "p":
                    print_cart_v2(int(parts[1]))
                elif cmd == "s":
                    similarity_v2(int(parts[1]), int(parts[2]), int(parts[3]))
    else:
        print("Error")

