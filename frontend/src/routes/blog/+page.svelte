<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet, mediaUrl } from '#lib/api';

	type Post = {
		slug: string;
		title: string;
		excerpt: string;
		category: string | null;
		featured_image_url: string | null;
		read_time_minutes: number;
	};

	let posts = $state<Post[]>([]);
	let error = $state('');

	onMount(async () => {
		try {
			posts = await apiGet<Post[]>('/blog');
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load posts.';
		}
	});
</script>

<section class="mx-auto max-w-6xl px-4 py-16">
	<h1 class="text-5xl">Blog</h1>
	{#if error}<p class="mt-8 text-red-700">{error}</p>{/if}
	<div class="mt-10 grid gap-6 md:grid-cols-3">
		{#each posts as post}
			<a href={`/blog/${post.slug}`} class="overflow-hidden rounded-2xl border border-navy/10 bg-white">
				{#if post.featured_image_url}
					<img src={mediaUrl(post.featured_image_url)} alt="" class="h-40 w-full object-cover" />
				{/if}
				<div class="p-5">
					<p class="text-xs font-semibold uppercase tracking-wide text-blue">{post.category}</p>
					<h2 class="mt-2 text-2xl">{post.title}</h2>
					<p class="mt-2 text-sm text-navy/70">{post.excerpt}</p>
				</div>
			</a>
		{/each}
	</div>
</section>
