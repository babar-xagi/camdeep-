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

<section class="page">
	<p class="eyebrow">Journal</p>
	<h1 class="mt-4 text-5xl md:text-6xl">Blog</h1>
	<p class="lede">Notes from classrooms, trainer visits, and school partnerships.</p>
	{#if error}<p class="mt-8 text-red-700">{error}</p>{/if}
	<div class="mt-10 grid gap-5 md:grid-cols-3">
		{#each posts as post}
			<a href={`/blog/${post.slug}`} class="card card-hover overflow-hidden">
				{#if post.featured_image_url}
					<img src={mediaUrl(post.featured_image_url)} alt="" class="h-44 w-full object-cover" />
				{/if}
				<div class="p-5">
					<p class="text-xs font-bold uppercase tracking-[0.16em] text-blue">{post.category}</p>
					<h2 class="mt-2 text-2xl">{post.title}</h2>
					<p class="mt-2 text-sm leading-6 text-navy/70">{post.excerpt}</p>
				</div>
			</a>
		{/each}
	</div>
</section>
