
import { BookStoreList } from '@/components/book-store-list';
import { IndexTemplate } from '@/components/layout/index-template';

export default function BookStoresPage() {
  return (
    <IndexTemplate
      container="wide"
      title={<>Find Local <span className="text-primary">Book Stores</span></>}
      description="Discover the best places to find academic textbooks, literature, and stationery."
    >
      <BookStoreList />
    </IndexTemplate>
  );
}
